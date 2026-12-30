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

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.65918 | -7.87366E-01 | 5.83475E+00 | -1.23052E+01 | -1.42136E+02 | 3.02996E+03 | -3.57451E+04 | 1.43968E+05 |

| surface | A14 | A16 | A18 |
|---|---|---|---|
| 1 | 2.64918E+05 | -1.75174E+07 | -1.99876E+07 |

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
