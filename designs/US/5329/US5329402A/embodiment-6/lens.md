# Zoom lens, 8 elements, 24.7 to 48.5 mm, f/3.6 to 4.6

- lens: US5329402A/embodiment-6
- source: US5329402A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 3.6 to 4.6
- half_field_deg: 42.3 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements and 1
aspheric surface. The focal length is 24.7 to 48.5 mm at f/3.6 to 4.6, with a half field of 42.3 to
24 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | 42.3 | 21.3527 | 41.1423 |
| 2 | 35 | not given | not given | 9.1653 | 51.4318 |
| 3 | 48.5 | 4.6 | 24 | 1.0302 | 64.9161 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.81 | 1.8 | 1.713 / 53.9 | element 1 |
| 2 | 18.243 | 5.75 | air |  |
| 3 | 45.898 | 1.8 | 1.79668 / 45.4 | element 2, asphere |
| 4 | 19.53 | 7.5 | air |  |
| 5 | 25.613 | 2.95 | 1.73038 / 25.5 | element 3 |
| 6 | 44.672 | d6 | air |  |
| 7 | 23.234 | 3.75 | 1.58144 / 40.8 | element 4 |
| 8 | -59.924 | 2.8 | air |  |
| 9 | 19.882 | 2.75 | 1.5168 / 64.1 | element 5 |
| 10 | 65.539 | 1.3 | air |  |
| 11 | -31.979 | 6 | 1.84666 / 23.8 | element 6 |
| 12 | 21.825 | 1.3 | air |  |
| 13 | 381.806 | 2.2 | 1.62588 / 35.7 | element 7 |
| 14 | -32.643 | 0.1 | air |  |
| 15 | -95.422 | 2.4 | 1.57501 / 41.4 | element 8 |
| 16 | -22.599 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.6783E-06 | -1.5935E-08 | 1.6728E-10 | -2.5327E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.1423 | mm | 0.1482 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.4318 | mm | 0.21 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.9161 | mm | 0.291 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is table 6 of the patent. The text heads both table 5 and table 6 with "Fifth Embodiment".
- The table has a stop 17 behind the last lens, 0.4984 in front of surface 16 at position 1 and up
  to 6.5016 behind it at position 3. It is a diaphragm of fixed size against stray light and left
  out here. The last thickness is the sum of the spaces d16 and d17.
- The table does not say where the aperture stop is.
- The index of the last lens is damaged in the text (". l 57501"). 1.57501 / 41.4 is a known glass,
  and all printed focal lengths and back focuses follow with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
