# Phone camera lens with a diffractive surface, 4 elements, 3.12 mm, f/2.8

- lens: US8451546B2/example-4
- source: US8451546B2
- example: example 4
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 2.8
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
- Entrance pupil diameter 1.114.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.7), (0, 27.9), (0, 36.6).
- Wavelengths: 0.58756, 0.43583, 0.48613, 0.54607, 0.65627 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.000 | air | stop |
| 2 | even asphere | 2.169 | 0.618 | 1.53113 / 55.8 | surface 1 in the patent |
| 3 | even asphere | -3.877 | 0.108 | air | surface 2 in the patent, diffractive |
| 4 | even asphere | 3.155 | 0.302 | 1.607 / 27.59 | surface 3 in the patent |
| 5 | even asphere | 1.435 | 0.534 | air | surface 4 in the patent |
| 6 | even asphere | -6.597 | 0.672 | 1.53113 / 55.8 | surface 5 in the patent |
| 7 | even asphere | -1.082 | 0.116 | air | surface 6 in the patent |
| 8 | even asphere | 4.723 | 0.521 | 1.53113 / 55.8 | surface 7 in the patent |
| 9 | even asphere | 0.963 | 0.676 | air | surface 8 in the patent |
| 10 | sphere | infinity | 0.500 | 1.5168 / 64.2 | surface 9 in the patent |
| 11 | sphere | infinity | 0.050 | air | surface 10 in the patent |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.437202E+00 | -2.254704E-02 | -5.902011E-02 | 4.271027E-02 | -1.399463E-01 | 0.000000E+00 |
| 3 | 0 | -4.893904E-02 | 2.258591E-02 | -3.190718E-03 | -1.393199E-01 | 0.000000E+00 |
| 4 | -3.119677E+00 | -5.941885E-02 | 6.342852E-02 | 1.477468E-01 | -1.635945E-01 | -1.748539E-02 |
| 5 | -2.401800E+00 | 2.208022E-02 | 3.793762E-04 | 8.184042E-02 | 4.347091E-02 | -9.881719E-02 |
| 6 | -3.406508E+01 | 7.285610E-02 | -3.527527E-02 | 8.396794E-03 | 8.952470E-03 | -3.309625E-03 |
| 7 | -4.661195E+00 | -8.945022E-02 | 6.931338E-02 | -1.306240E-03 | 1.245177E-02 | -6.882913E-03 |
| 8 | -3.925109E+01 | -2.105378E-01 | 2.304597E-02 | 5.330480E-02 | -2.951132E-02 | 4.705947E-03 |
| 9 | -5.560141E+00 | -1.385503E-01 | 5.656882E-02 | -2.099597E-02 | 4.641824E-03 | -5.195757E-04 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -5.938180E-03 | 9.700981E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.012 | printed | table 16 |
| bf | paraxial focus from surface 11 |  | 0.050 | mm | 0.017 | printed | table 13, last distance |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Total length, the sum of all distances with the full thickness of the plate: 4.096 mm. Largest
  image height: 2.36 mm.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0009 mm RMS on the axis and at most 0.0031 mm up to the field of the
  printed image height.
- The sign of the diffractive terms was tested. With the printed sign the focus moves by less than
  0.008 mm between blue, green and red. With the other one nothing is sharp.
