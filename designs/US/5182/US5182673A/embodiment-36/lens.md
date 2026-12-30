# Zoom lens, 10 elements, 36.003 to 101.943 mm, f/2.63 to 5.76

- lens: US5182673A/embodiment-36
- source: US5182673A
- example: Embodiment 36 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.003 to 101.943
- f_number: 2.63 to 5.76
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36.003 to 101.943 mm at f/2.63 to
5.76, with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|
| 1 | 36.003 | 2.63 | 32.05 | 26.289 | 7.146793 |
| 2 | 60.6 | not given | not given | 10.295 | 17.54439 |
| 3 | 101.943 | 5.76 | 11.75 | 0.8 | 35.02174 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.491 | 1.2 | 1.835 / 42.98 | element 1 |
| 2 | 32.78 | 2.229 | air |  |
| 3 | 36.945 | 3.873 | 1.84666 / 23.83 | element 2 |
| 4 | 125.708 | d4 | air |  |
| 5 | 20.837 | 6.449 | 1.60342 / 38.01 | element 3 |
| 6 | -675.014 | 0.1 | air |  |
| 7 | 20.323 | 5.929 | 1.56732 / 42.84 | element 4, asphere |
| 8 | -316.249 | 0.614 | air |  |
| 9 | -77.437 | 0.8 | 1.84666 / 23.83 | element 5 |
| 10 | 13.506 | 4.006 | 1.48749 / 70.44 | element 6 |
| 11 | -257.928 | 1.64 | air |  |
| 12 | infinity | 7.487 | air | stop |
| 13 | 66.743 | 5.615 | 1.69895 / 30.05 | element 7 |
| 14 | -12.854 | 1 | 1.835 / 42.98 | element 8 |
| 15 | -96.787 | 8.929 | air |  |
| 16 | -14.214 | 1.2 | 1.755 / 52.32 | element 9, asphere |
| 17 | -232.465 | 3.172 | 1.84666 / 23.83 | element 10 |
| 18 | -47.177 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.275641 | -4.13955E-06 | -9.53295E-09 | -1.51828E-10 | 5.09109E-13 |
| 16 | 0.099137 | 1.17216E-05 | 2.32882E-07 | -2.17807E-09 | 1.49342E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.003 | mm | 0.144 | printed | Embodiment 36 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 36 in text.md |
| f_3 | focal length | position 3 | 101.943 | mm | 0.408 | printed | Embodiment 36 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
