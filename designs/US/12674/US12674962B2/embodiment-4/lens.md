# Miniature camera lens, 4 elements, 1.85 mm, f/2.09

- lens: US12674962B2/embodiment-4
- source: US12674962B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 2.09
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 4 elements and 8 aspheric surfaces. The focal length is 1.85 mm at
f/2.09.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 1.227 | 0.432 | 1.54 / 55.99 | element 1, asphere |
| 3 | -5.295 | 0.174 | air | asphere |
| 4 | -1.25 | 0.206 | 1.64 / 23.97 | element 2, asphere |
| 5 | -2.947 | 0.099 | air | asphere |
| 6 | -1.348 | 0.322 | 1.54 / 55.99 | element 3, asphere |
| 7 | -0.611 | 0.123 | air | asphere |
| 8 | 0.943 | 0.297 | 1.54 / 55.99 | element 4, asphere |
| 9 | 0.509 | 0.456 | air | asphere |
| 10 | infinity | 0.145 | 1.52 / 64.17 |  |
| 11 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -17.677 | 9.943E-01 | -6.2899E+00 | 3.0346E+01 | -1.3278E+02 | 1.3823E+02 | 1.1516E+03 | -4.5692E+03 |
| 3 | 16.978 | -1.2031E+00 | 1.4692E+00 | -9.8652E+00 | -9.5128E+00 | 3.185E+02 | -1.1052E+03 | 1.3239E+03 |
| 4 | 0.93925 | -2.4454E+00 | 1.942E+00 | 4.898E+01 | -1.5291E+02 | 1.3321E+02 | 4.376E+01 | -1.1716E+02 |
| 5 | -473.79 | -1.9149E+00 | 4.1214E+00 | 6.1988E+00 | -1.7383E+01 | -2.3826E-01 | 1.1852E+01 | 1.2013E+01 |
| 6 | -38.532 | 7.8128E-01 | -4.8461E+00 | 1.8136E+01 | -3.8729E+01 | 1.3797E+01 | 5.7029E+01 | -8.0336E+00 |
| 7 | -1.1165 | 1.8266E+00 | -3.8261E+00 | 5.7032E+00 | -4.3867E+00 | -5.4906E+00 | 1.0154E+01 | -7.6711E-01 |
| 8 | -4.238 | -2.066E-01 | -1.2578E+00 | 4.0927E+00 | -6.4212E+00 | 5.4653E+00 | -2.3804E+00 | 4.161E-01 |
| 9 | -3.8138 | -3.2016E-01 | 1.2003E-01 | 1.813E-01 | -3.6559E-01 | 2.6538E-01 | -9.1917E-02 | 1.3423E-02 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 7.2748E+02 | 1.47E+04 | -8.7349E+03 |
| 3 | -7.5494E+02 | 3.6408E+02 | 5.3602E+02 |
| 4 | 1.6239E+02 | 1.5441E+02 | -6.1837E+02 |
| 5 | 1.1609E+01 | -6.9701E+01 | -9.7679E+00 |
| 6 | -1.3888E+02 | 3.8977E+01 | 1.1021E+02 |
| 7 | -2.1179E-01 | 1.8809E+00 | -2.7567E+00 |
| 8 | 3.6928E-03 | 9.4193E-04 | -1.7695E-03 |
| 9 | -2.8542E-04 | -1.2162E-04 | 4.4872E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power |  | 2.83 | mm | 0.0113 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | None deg | 1.81 | mm | 0.0362 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.901196), `ih`
  (calculated 0.0322677). The patent means something else, or the number was misread.
