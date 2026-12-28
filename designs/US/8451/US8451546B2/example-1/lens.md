# Phone camera lens with a diffractive surface, 4 elements, 4.25 mm, f/2.91

- lens: US8451546B2/example-1
- source: US8451546B2
- example: example 1
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.91
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens for a phone with four plastic elements and a cover glass. By Panasonic, from the
patent "Image pickup lens, image pickup device using same, and portable device equipped with the
image pickup device". A diffractive pattern on the back of the first element corrects the color
error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 0.54607 um, first order, so in radians 2π φ / 0.00054607. At another wavelength λ the path is φ
  λ / 0.54607. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.46.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.4), (0, 25), (0, 33.2).
- Wavelengths: 0.58756, 0.43583, 0.48613, 0.54607, 0.65627 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.000 | air | stop |
| 2 | even asphere | 1.661 | 0.545 | 1.53113 / 55.8 | surface 1 in the patent |
| 3 | even asphere | 23.076 | 0.100 | air | surface 2 in the patent, diffractive |
| 4 | even asphere | 3.248 | 0.350 | 1.607 / 27.59 | surface 3 in the patent |
| 5 | even asphere | 1.669 | 0.927 | air | surface 4 in the patent |
| 6 | even asphere | -172.082 | 0.604 | 1.53113 / 55.8 | surface 5 in the patent |
| 7 | even asphere | -2.796 | 1.100 | air | surface 6 in the patent |
| 8 | even asphere | -2.616 | 0.388 | 1.53113 / 55.8 | surface 7 in the patent |
| 9 | even asphere | 3.984 | 0.111 | air | surface 8 in the patent |
| 10 | sphere | infinity | 0.500 | 1.5168 / 64.2 | surface 9 in the patent |
| 11 | sphere | infinity | 0.050 | air | surface 10 in the patent |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.835990E-01 | 1.256528E-02 | -2.257161E-03 | 2.532202E-03 | -6.682674E-03 | 3.245110E-02 | -2.243557E-02 |
| 3 | 0 | 1.015556E-02 | -5.271430E-02 | 6.256557E-02 | 3.830157E-02 | -4.035339E-02 | -9.609272E-03 |
| 4 | 0 | -2.151661E-02 | -6.078127E-02 | 7.053659E-02 | 6.824462E-02 | -6.878876E-02 | -1.063963E-02 |
| 5 | -1.488844E+00 | 3.324131E-02 | -1.746148E-02 | 3.426944E-02 | 4.835814E-02 | -2.076535E-02 | -1.695685E-02 |
| 6 | 1.340455E+04 | -5.826808E-03 | 5.395891E-04 | -2.029325E-03 | 2.210879E-04 | 3.850253E-04 | 7.252002E-05 |
| 7 | -6.977746E+00 | -2.331346E-02 | 9.666667E-03 | -2.208196E-03 | 2.306356E-03 | -2.678594E-04 | -2.928607E-05 |
| 8 | 0 | -6.151879E-02 | 1.760126E-02 | 2.019762E-05 | -1.296610E-04 | 7.466119E-06 | -1.802590E-06 |
| 9 | -1.515303E+01 | -6.085262E-02 | 7.296019E-03 | -1.374285E-03 | 2.607752E-04 | -1.764292E-05 | -1.084897E-06 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -5.129320E-03 | 6.461326E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | table 4 |
| bf | paraxial focus from surface 11 |  | 0.050 | mm | 0.017 | printed | table 1, last distance |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Total length, the sum of all distances with the full thickness of the plate: 4.675 mm. Largest
  image height: 2.835 mm.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0002 mm RMS on the axis and at most 0.0016 mm up to the field of the
  printed image height.
- The sign of the diffractive terms was tested. With the printed sign the focus moves by less than
  0.015 mm between blue, green and red. With the other one nothing is sharp.
- The largest field angle, 33.2 deg, gives a height of 2.80 mm. The printed 2.835 mm needs about
  33.5 deg. The large K of surface 6 is printed so. Its conic ends 1.486 mm from the axis, so a few
  rays at the rim of the pupil miss it at the edge of the field (0.6 % at 33.2 deg).
