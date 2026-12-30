# Zoom lens, 12 elements, 36 to 102.5 mm, f/3.6 to 4.6

- lens: US4871239A/embodiment-2
- source: US4871239A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102.5
- f_number: 3.6 to 4.6
- half_field_deg: 30.965 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 1 aspheric surface. The focal length
is 36 to 102.5 mm at f/3.6 to 4.6, with a half field of 30.965 to 11.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 30.965 | 0.8 | 15.322 | 9.095 | 36.11305 |
| 2 | 60 | 4.1 | 19.8 | 11.614 | 9.138 | 7.415 | 43.97429 |
| 3 | 102.5 | 4.6 | 11.9 | 20.749 | 2.5 | 6.175 | 51.85663 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.261 | 2.2 | 1.84666 / 23.83 | element 1 |
| 2 | 54.151 | 7.284 | 1.58913 / 61.11 | element 2 |
| 3 | -153.458 | 0.1 | air |  |
| 4 | 33.439 | 3.75 | 1.6968 / 56.47 | element 3 |
| 5 | 61.255 | d5 | air |  |
| 6 | 69.783 | 1.3 | 1.7725 / 49.77 | element 4 |
| 7 | 15.036 | 4.4 | air |  |
| 8 | -96.027 | 1.2 | 1.6968 / 56.47 | element 5 |
| 9 | 34.333 | 0.3 | air |  |
| 10 | 23.349 | 3 | 1.84666 / 23.83 | element 6 |
| 11 | 12856.76 | 1.55 | air |  |
| 12 | -25.916 | 1.2 | 1.618 / 63.45 | element 7 |
| 13 | -1105.57 | d13 | air |  |
| 14 | 29.346 | 3.079 | 1.51728 / 69.43 | element 8 |
| 15 | -50.406 | 0.15 | air |  |
| 16 | 23.837 | 5.7 | 1.51742 / 52.15 | element 9 |
| 17 | -19.337 | 2.2 | 1.80741 / 31.59 | element 10 |
| 18 | 75.457 | d18 | air |  |
| 19 | 156.148 | 3.6 | 1.6779 / 55.38 | element 11, asphere |
| 20 | -21.719 | 6.23 | air |  |
| 21 | -16.522 | 1.5 | 1.805 / 40.97 | element 12 |
| 22 | -39.152 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | 0 | -1.4228E-05 | -1.3423E-08 | -1.456E-11 | -2.5478E-15 | -1.4573E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of d5 is printed as 0.600; the printed sum of all distances shows that 0.800 is
  meant. All printed sums stay 0.2 mm longer than the table, so one thickness may be 0.2 mm too
  small.
- The index of surface 21 is printed as 1.605 with the Abbe number 40.97. 1.805 is meant, the glass
  that the other embodiments print with this Abbe number; with it the focal lengths follow.
- The image distance is not printed.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
