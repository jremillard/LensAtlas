# Phone camera lens with a diffractive surface, 4 elements, 3.2 mm, f/2.8

- lens: US8451546B2/example-3
- source: US8451546B2
- example: example 3
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 2.8
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens for a phone with four plastic elements and a cover glass. By Panasonic, from the
patent "Image pickup lens, image pickup device using same, and portable device equipped with the
image pickup device". A diffractive pattern on the front of the second element corrects the color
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
- Entrance pupil diameter 1.143.
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.5), (0, 26.4), (0, 35).
- Wavelengths: 0.58756, 0.43583, 0.48613, 0.54607, 0.65627 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.000 | air | stop |
| 2 | even asphere | 1.708 | 0.484 | 1.53113 / 55.8 | surface 1 in the patent |
| 3 | even asphere | -37.421 | 0.100 | air | surface 2 in the patent |
| 4 | even asphere | 2.726 | 0.335 | 1.607 / 27.59 | surface 3 in the patent, diffractive |
| 5 | even asphere | 1.493 | 0.640 | air | surface 4 in the patent |
| 6 | even asphere | -3.859 | 0.623 | 1.53113 / 55.8 | surface 5 in the patent |
| 7 | even asphere | -1.226 | 0.374 | air | surface 6 in the patent |
| 8 | even asphere | 3.487 | 0.469 | 1.53113 / 55.8 | surface 7 in the patent |
| 9 | even asphere | 1.127 | 0.505 | air | surface 8 in the patent |
| 10 | sphere | infinity | 0.500 | 1.5168 / 64.2 | surface 9 in the patent |
| 11 | sphere | infinity | 0.050 | air | surface 10 in the patent |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.261900E-01 | -4.246192E-03 | -2.536003E-03 | 3.428554E-02 | 6.024591E-02 | -1.595411E-01 | -1.242687E-04 | -1.958825E-04 |
| 3 | 2.479300E+03 | 3.844736E-02 | -1.498137E-02 | 1.864487E-01 | 1.528133E-01 | -4.570950E-01 | -3.457616E-04 | -2.170559E-05 |
| 4 | -1.802726E+00 | 1.894560E-02 | -6.707071E-02 | 2.469308E-01 | 1.029031E-01 | -3.213336E-01 | -5.757518E-02 | -2.728640E-02 |
| 5 | -8.118938E-01 | 3.410890E-02 | -6.773099E-02 | 6.751520E-02 | 2.238924E-01 | -1.484286E-01 | 3.420919E-02 | -2.007409E-01 |
| 6 | -3.706628E+01 | -4.994049E-02 | -9.365243E-03 | 4.247712E-02 | -5.000036E-02 | 1.146947E-02 | 8.103217E-03 | 3.071397E-03 |
| 7 | -2.866857E+00 | -6.574705E-02 | 4.602873E-02 | -4.515028E-02 | 3.801388E-02 | -5.550449E-03 | 1.234833E-04 | -6.823510E-04 |
| 8 | -5.349633E+01 | -1.375236E-01 | 5.108674E-02 | -2.935753E-03 | -1.403814E-03 | 2.157411E-04 | 1.875865E-06 | -1.353096E-06 |
| 9 | -5.370605E+00 | -1.088572E-01 | 4.342817E-02 | -1.428086E-02 | 2.539762E-03 | -1.935096E-04 | 4.099155E-06 | -2.117909E-07 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -8.036850E-03 | 2.248777E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.05 | printed | table 12 |
| bf | paraxial focus from surface 11 |  | 0.050 | mm | 0.017 | printed | table 9, last distance |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Total length, the sum of all distances with the full thickness of the plate: 4.08 mm. Largest
  image height: 2.268 mm.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0011 mm RMS on the axis and at most 0.0144 mm up to the field of the
  printed image height.
- The sign of the diffractive terms was tested. With the printed sign the focus moves by less than
  0.009 mm between blue, green and red. With the other one nothing is sharp.
