# Zoom lens, 11 elements, 1 to 2.61 mm, f/1.88 to 2.88

- lens: US10551601B2/example-4
- source: US10551601B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.61
- f_number: 1.88 to 2.88
- half_field_deg: 51.5 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and a manufacturing
method of the zoom lens". It has 11 elements and 5 aspheric surfaces. The focal length is 1 to 2.61
mm at f/1.88 to 2.88, with a half field of 51.5 to 24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.88 | 51.5 | 2.9146 | 0.14493 | 0.8139 | 0.74153 |
| 2 | 1.58 | 2.36 | 38.6 | 1.45214 | 1.1602 | 0.85831 | 0.58058 |
| 3 | 2.61 | 2.88 | 24 | 0.47826 | 2.80044 | 0.81112 | 0.21655 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.64261 | 0.21739 | 1.6968 / 55.52 | element 1, asphere |
| 2 | 1.44928 | 1.05797 | air |  |
| 3 | -5.58998 | 0.11594 | 1.59201 / 67.02 | element 2 |
| 4 | 4.19179 | 0.30379 | air | asphere |
| 5 | 4.84283 | 0.30436 | 1.84666 / 23.8 | element 3 |
| 6 | -67.97868 | d6 | air |  |
| 7 | infinity | 0.07246 | air | stop |
| 8 | 1.86965 | 0.44802 | 1.72903 / 54.04 | element 4, asphere |
| 9 | -7.50935 | 0.02898 | air | asphere |
| 10 | 3.22848 | 0.23509 | 1.497 / 81.73 | element 5 |
| 11 | 9.75758 | 0.08695 | 1.64769 / 33.72 | element 6 |
| 12 | 1.73854 | 0.38272 | air |  |
| 13 | 23.07107 | 0.08696 | 1.7495 / 35.25 | element 7 |
| 14 | 1.45638 | 0.55736 | 1.497 / 81.73 | element 8 |
| 15 | -2.1748 | d15 | air |  |
| 16 | -167.23232 | 0.11594 | 1.713 / 53.94 | element 9 |
| 17 | 17.28659 | d17 | air | asphere |
| 18 | 13.39219 | 0.51738 | 1.72916 / 54.61 | element 10 |
| 19 | -2.7674 | d19 | air |  |
| 20 | -2.7685 | 0.11594 | 1.48749 / 70.32 | element 11 |
| 21 | -20.23344 | 0.02899 | air |  |
| 22 | infinity | 0.06812 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.02174 | air |  |
| 24 | infinity | 0.10145 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.2174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.26979E-02 | -1.33695E-03 | 5.16445E-05 |
| 4 | 0 | -3.36717E-03 | -1.25425E-03 | -1.81979E-03 |
| 8 | 0 | -1.52678E-02 | 7.22094E-04 | -4.02217E-04 |
| 9 | 0 | 2.01074E-02 | 0 | 0 |
| 17 | 0 | 2.34398E-02 | 4.67999E-04 | 7.54536E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.38 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 51.5 deg, position 1 | 1.044 | mm | 0.0209 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.00632 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 2.61 | mm | 0.0104 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.39088). The
  patent means something else, or the number was misread.
