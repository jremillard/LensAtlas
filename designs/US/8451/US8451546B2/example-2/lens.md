# Phone camera lens with a diffractive surface, 4 elements, 4.19 mm, f/2.87

- lens: US8451546B2/example-2
- source: US8451546B2
- example: example 2
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2.87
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.7), (0, 25.3), (0, 33.8).
- Wavelengths: 0.58756, 0.43583, 0.48613, 0.54607, 0.65627 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.000 | air | stop |
| 2 | even asphere | 1.850 | 0.548 | 1.53113 / 55.8 | surface 1 in the patent |
| 3 | even asphere | -31.812 | 0.100 | air | surface 2 in the patent, diffractive |
| 4 | even asphere | 3.890 | 0.388 | 1.607 / 27.59 | surface 3 in the patent |
| 5 | even asphere | 1.719 | 0.922 | air | surface 4 in the patent |
| 6 | even asphere | -64.542 | 1.046 | 1.53113 / 55.8 | surface 5 in the patent |
| 7 | even asphere | -1.822 | 0.700 | air | surface 6 in the patent |
| 8 | even asphere | -4.318 | 0.350 | 1.53113 / 55.8 | surface 7 in the patent |
| 9 | even asphere | 2.504 | 0.435 | air | surface 8 in the patent |
| 10 | sphere | infinity | 0.500 | 1.5168 / 64.2 | surface 9 in the patent |
| 11 | sphere | infinity | 0.050 | air | surface 10 in the patent |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.608154E-01 | 1.030298E-02 | -4.479538E-03 | 6.375463E-04 | -7.714657E-03 | 3.052643E-02 | -2.257328E-02 |
| 3 | -4.725075E+01 | 1.351237E-02 | -6.251489E-02 | 5.825343E-02 | 4.110212E-02 | -3.802001E-02 | -1.709984E-02 |
| 4 | 0 | -2.458998E-02 | -6.320703E-02 | 6.413006E-02 | 6.659626E-02 | -6.536871E-02 | -7.140583E-03 |
| 5 | -1.953135E+00 | 2.398750E-02 | -2.072448E-02 | 2.498276E-02 | 3.640419E-02 | -2.192394E-02 | -5.764063E-03 |
| 6 | -3.019753E+01 | -2.867335E-03 | 1.556527E-03 | -1.511765E-03 | 2.084730E-04 | 2.703016E-04 | -9.186031E-06 |
| 7 | -3.902465E+00 | -2.024609E-02 | 8.904531E-03 | -3.148966E-03 | 2.103926E-03 | -2.639683E-04 | -9.578690E-06 |
| 8 | 0 | -6.187455E-02 | 1.615501E-02 | -2.556963E-04 | -1.634418E-04 | 7.035871E-06 | 2.628160E-08 |
| 9 | -1.087798E+01 | -4.607647E-02 | 8.045167E-03 | -1.719407E-03 | 2.233170E-04 | -1.218059E-05 | -2.008787E-07 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -4.322202E-03 | 1.138711E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.017 | printed | table 8 |
| bf | paraxial focus from surface 11 |  | 0.050 | mm | 0.017 | printed | table 5, last distance |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Total length, the sum of all distances with the full thickness of the plate: 5.04 mm. Largest
  image height: 2.835 mm.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0001 mm RMS on the axis and at most 0.0023 mm up to the field of the
  printed image height.
- The sign of the diffractive terms was tested. With the printed sign the focus moves by less than
  0.011 mm between blue, green and red. With the other one nothing is sharp.
