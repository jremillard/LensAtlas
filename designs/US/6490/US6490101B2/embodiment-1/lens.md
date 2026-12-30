# Zoom lens, 11 elements, 36 to 36.7 mm, f/3.6 to 4

- lens: US6490101B2/embodiment-1
- source: US6490101B2
- example: Embodiment 1 (table 1) in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 36.7
- f_number: 3.6 to 4
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system". It has
11 elements and 2 aspheric surfaces. The focal length is 36 to 36.7 mm at f/3.6 to 4, with a half
field of 22.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d20 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 22.4 | 10.11 | 57.8 |
| 2 | 36.08 | 3.65 | not given | 9.178 | 57.82942 |
| 3 | 36.7 | 4 | not given | 2.522 | 58.04821 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.124 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 25.971 | 9.762 | air |  |
| 3 | 78.25 | 2 | 1.72916 / 54.7 | element 2 |
| 4 | 23.763 | 0.2 | 1.527 / 43.7 | element 3 |
| 5 | 20.145 | 12.571 | air | asphere |
| 6 | 54.893 | 6.437 | 1.74 / 28.3 | element 4 |
| 7 | 210.588 | 1.372 | air |  |
| 8 | 132.266 | 8.948 | 1.53172 / 48.9 | element 5 |
| 9 | -28.702 | 9.996 | 1.804 / 46.6 | element 6 |
| 10 | -564.709 | 0.472 | air |  |
| 11 | -201.092 | 6.024 | 1.51454 / 54.7 | element 7 |
| 12 | -33.441 | d12 | air |  |
| 13 | 31.71 | 6.342 | 1.48749 / 70.2 | element 8 |
| 14 | -78.83 | 1.48 | 1.84666 / 23.8 | element 9 |
| 15 | -250.813 | 8.802 | air |  |
| 16 | infinity | 9.067 | air | stop |
| 17 | 85.034 | 1.3 | 1.84666 / 23.8 | element 10 |
| 18 | 42.504 | 1.143 | air |  |
| 19 | 162.143 | 2.861 | 1.58636 / 60.9 | element 11 |
| 20 | -97.132 | d20 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 4.304E-06 | -2.134E-09 | -3.556E-12 |
| 20 | 0 | 9.007E-06 | 8.322E-09 | 5.314E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 1 (table 1) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 57.8 | mm | 0.216 | printed | Embodiment 1 (table 1) in text.md |
| f_2 | focal length | position 2 | 36.08 | mm | 0.144 | printed | Embodiment 1 (table 1) in text.md |
| f_3 | focal length | position 3 | 36.7 | mm | 0.147 | printed | Embodiment 1 (table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the second and third position are the settings for a close object, at the magnifications
  -0.025 and -0.2. The file gives them with the object at infinity, as the printed focal lengths
  are. The printed back focus, 58.73 and 65.39, belongs to the close object: it is the calculated
  one plus 0.025 and 0.2 times the focal length.
- The patent prints A6 as -0.2134 x 10^-5 (surface 5) and 0.8322 x 10^-5 (surface 19 of the patent).
  The powers are taken as 10^-8: so it is in embodiments 2 to 4, with numbers of the same size, and
  the rays are then sharp over the whole field. As printed no picture is formed. The diaphragm is
  surface 16 here, so the surfaces 16 to 19 of the patent are 17 to 20.
- The table was read by an AI from the text of the patent and traced before it was taken.
