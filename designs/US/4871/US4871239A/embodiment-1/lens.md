# Zoom lens, 12 elements, 36 to 102.5 mm, f/3.6 to 4.6

- lens: US4871239A/embodiment-1
- source: US4871239A
- example: Embodiment 1 in text.md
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
| 1 | 36 | 3.6 | 30.965 | 0.8 | 14.922 | 9.011 | 36.07572 |
| 2 | 60 | 4.1 | 19.8 | 11.647 | 8.935 | 7.331 | 43.73902 |
| 3 | 102.5 | 4.6 | 11.9 | 20.843 | 2.5 | 6.091 | 51.41097 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.288 | 2.2 | 1.84666 / 23.64 | element 1 |
| 2 | 55.893 | 7.2 | 1.58913 / 61.11 | element 2 |
| 3 | -161.551 | 0.1 | air |  |
| 4 | 33.216 | 3.75 | 1.6968 / 56.47 | element 3 |
| 5 | 62.721 | d5 | air |  |
| 6 | 69.672 | 1.3 | 1.7725 / 49.77 | element 4 |
| 7 | 15.014 | 4.4 | air |  |
| 8 | -96.491 | 1.2 | 1.6968 / 56.47 | element 5 |
| 9 | 34.25 | 0.3 | air |  |
| 10 | 23.484 | 3 | 1.84666 / 23.83 | element 6 |
| 11 | 14682.12 | 1.55 | air |  |
| 12 | -25.908 | 1.2 | 1.618 / 63.45 | element 7 |
| 13 | -1134.12 | d13 | air |  |
| 14 | 35.48 | 3 | 1.51728 / 69.43 | element 8 |
| 15 | -41.335 | 0.15 | air |  |
| 16 | 20.133 | 5.7 | 1.51742 / 52.15 | element 9 |
| 17 | -20.017 | 2.2 | 1.80741 / 31.59 | element 10 |
| 18 | 44.333 | d18 | air |  |
| 19 | 55.092 | 3.6 | 1.671 / 51.73 | element 11 |
| 20 | -24.639 | 6.205 | air |  |
| 21 | -16.689 | 1.5 | 1.805 / 40.97 | element 12, asphere |
| 22 | -43.034 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | -1.4214E-05 | -5.5768E-08 | -2.9653E-11 | -8.2958E-14 | -5.5388E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first and the last value of d5 are printed as 0.600 and 20.643. The printed sums of all
  distances (73.488, 76.668, 78.189) show that 0.800 and 20.843 are meant; with them the focal
  lengths follow to 0.03 percent. All three printed sums stay 0.2 mm longer than the table, so one
  thickness may be 0.2 mm too small.
- The image distance is not printed.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
