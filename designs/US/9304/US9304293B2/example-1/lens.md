# Camera lens, 3 elements, 1.151 mm, f/2.88

- lens: US9304293B2/example-1
- source: US9304293B2
- example: Example 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.151
- f_number: 2.88
- half_field_deg: 30.16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta, Inc. from the patent "Imaging lens, imaging apparatus and mobile
terminal device". It has 3 elements and one aspheric surface. The focal length is 1.151 mm at
f/2.88, with a half field of 30.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1642 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4873 | 0.119 | 1.56587 / 34.99 | element 1, asphere |
| 2 | infinity | 0.3089 | 1.5169 / 61.89 | stop |
| 3 | infinity | 0.05 | 1.56494 / 34.99 | element 2 |
| 4 | 0.8057 | 0.1591 | air |  |
| 5 | 1.2157 | 0.3045 | 1.515 / 51.99 | element 3 |
| 6 | 2.5787 | 0.0851 | air |  |
| 7 | infinity | 0.35 | 1.4714 / 66.01 |  |
| 8 | infinity | 0.0676 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.65918 | -7.87366E-01 | 5.83475E+00 | -1.23052E+01 | -1.42136E+02 | 3.02996E+03 | -3.57451E+04 | 1.43968E+05 | 2.64918E+05 | -1.75174E+07 |
| 4 | -56.5823 | 6.28068E-01 | 3.00129E+00 | 0 | 7.74543E+01 | -1.99521E+03 | 8.8481E+03 | 1.68638E+05 | 2.64918E+05 | -1.75174E+07 |
| 5 | -30 | 0 | -1.58845E+00 | 0 | -2.99162E+01 | 5.8601E+02 | -5.96898E+03 | 3.3553E+04 | -9.12256E+04 | 9.30355E+04 |
| 6 | -7.56873 | 0 | -8.51293E-01 | 0 | -7.78094E+00 | 3.84309E+01 | -1.23938E+02 | 1.22997E+02 | 1.9908E+02 | -6.24597E+02 |

| surface | A18 |
|---|---|
| 1 | -1.99876E+07 |
| 4 | -1.99876E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.151 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.4235 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 30.1642 deg | 0.714 | mm | 0.0143 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.387305), `ih`
  (calculated 0.673933). The patent means something else, or the number was misread.
