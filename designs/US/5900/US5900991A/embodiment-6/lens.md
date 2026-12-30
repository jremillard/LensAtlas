# Zoom lens, embodiment 6

- lens: US5900991A/embodiment-6
- source: US5900991A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.1 to 67
- f_number: 4.12 to 9.52
- half_field_deg: 36.27 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact wide-angle zoom lens
system". It has 6 elements and 2 aspheric surfaces. The focal length is 29.1 to 67 mm at f/4.12 to
9.52, with a half field of 36.27 to 17.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 29.1 | 4.12 | 36.27 | 7.486 | 8.462 |
| 2 | 67 | 9.52 | 17.9 | 1.3 | 43.554 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.769 | 1.74 | 1.81474 / 37.03 | element 1 |
| 2 | 130.842 | 0.79 | air | asphere |
| 3 | 142.066 | 3.76 | 1.497 / 81.61 | element 2 |
| 4 | -12.262 | 1.72 | air |  |
| 5 | -30.785 | 3.79 | 1.497 / 81.61 | element 3 |
| 6 | -9.729 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -24.667 | 1.6 | 1.80518 / 25.46 | element 4, asphere |
| 9 | -14.968 | 3 | air |  |
| 10 | -12.921 | 0.8 | 1.834 / 37.34 | element 5 |
| 11 | -50.856 | 2.44 | air |  |
| 12 | -11.679 | 0.8 | 1.8042 / 46.5 | element 6 |
| 13 | -23.879 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 200 | 2.636552815117E-04 | 2.065717101246E-06 | 3.455605321177E-08 |
| 8 | -20.7456495743 | -1.588541299346E-04 | 2.244194501288E-06 | -1.732353552749E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.462 | mm | 0.1746 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 67 | mm | 0.268 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.554 | mm | 0.402 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
