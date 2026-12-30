# Zoom lens, 3 elements, 35.01 to 79.98 mm, f/16 to 17.7

- lens: US5381269A/embodiment-1
- source: US5381269A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 35.01 to 79.98
- f_number: 16 to 17.7
- half_field_deg: 31.7 to 15
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 3 elements with spherical
surfaces only. The focal length is 35.01 to 79.98 mm at f/16 to 17.7, with a half field of 31.7 to
15 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are printed with three decimals and without a wavelength. The same company gives them
  at the e line (546.1 nm) in sister patents.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d2 | d7 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 69.99 | 16 | 4.491 | 62.72 | not given |
| 2 | 47 | 12.1 | 12.082 | 46.59 | not given |
| 3 | 35.01 | 10 | 20 | 38.17 | 31.7 |
| 4 | 79.98 | 17.7 | 2.553 | 69.73 | 15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 234.733 | 2.5 | 1.501 / 56.4 | element 1 |
| 2 | 18.202 | d2 | air |  |
| 3 | 11.774 | 3.87 | 1.589 / 61.3 | element 2 |
| 4 | 96.685 | 7.74 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | -11.609 | 3 | 1.805 / 25.4 | element 3 |
| 7 | -14.87 | d7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 69.99 | mm | 0.3 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 62.72 | mm | 0.35 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 47 | mm | 0.3 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.59 | mm | 0.35 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 35.01 | mm | 0.3 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 38.17 | mm | 0.35 | printed | Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 79.98 | mm | 0.3 | printed | Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 69.73 | mm | 0.35 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices have three decimals only, so the focal lengths are 0.15 to 0.6 % longer than printed.
- The patent also prints the best focus in front of the paraxial one ("best focus"); the real rays
  show the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
