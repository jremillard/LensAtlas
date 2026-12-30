# Zoom lens, 13 elements, 9.0879 to 71.9443 mm, f/2

- lens: US5870231A/embodiment-8
- source: US5870231A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.0879 to 71.9443
- f_number: 2
- half_field_deg: 24.985 to 3.105
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 9.0879 to 71.9443 mm at f/2, with a half field of
24.985 to 3.105 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.0879 | 2 | 24.985 | 1.5 | 38.4571 | 11.0525 | 13.15067 |
| 2 | 25.4541 | 2 | 8.905 | 23.4931 | 16.4634 | 8.3227 | 15.88193 |
| 3 | 71.9443 | 2 | 3.105 | 38.4571 | 1.5 | 12.3498 | 11.85119 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.3064 | 2 | 1.81264 / 25.43 | element 1 |
| 2 | 49.4318 | 6.9893 | 1.57098 / 71.3 | element 2 |
| 3 | -493.3354 | 0.1 | air |  |
| 4 | 44.4729 | 5.0402 | 1.57098 / 71.3 | element 3 |
| 5 | 159.9973 | d5 | air |  |
| 6 | 534.2111 | 1.2 | 1.60548 / 60.7 | element 4 |
| 7 | 13.2125 | 5.5523 | air |  |
| 8 | -24.0097 | 1.2 | 1.60548 / 60.7 | element 5 |
| 9 | 44.417 | 0.15 | air |  |
| 10 | 28.2387 | 2.5673 | 1.84281 / 21 | element 6 |
| 11 | 124.0326 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | -161.4478 | 3.5017 | 1.88814 / 40.78 | element 7 |
| 14 | -42.452 | 9.0158 | air |  |
| 15 | 15.5014 | 2.4985 | 1.43985 / 94.97 | element 8 |
| 16 | 2063.2815 | 1.3557 | air |  |
| 17 | -29.4506 | 1 | 1.85649 / 32.28 | element 9 |
| 18 | 92.3301 | d18 | air |  |
| 19 | 73.9904 | 6.9228 | 1.59446 / 68.3 | element 10 |
| 20 | -22.6637 | 0.1475 | air |  |
| 21 | 26.7146 | 2.4984 | 1.82017 / 46.62 | element 11 |
| 22 | -428.2264 | 1.7902 | air |  |
| 23 | -29.2516 | 1.5 | 1.85504 / 23.78 | element 12 |
| 24 | -147.214 | 2 | air |  |
| 25 | infinity | 5 | 1.51825 / 64.15 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.0879 | mm | 0.0364 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 25.4541 | mm | 0.102 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 71.9443 | mm | 0.288 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- n11 is printed as 1.82917 / 46.62 and was read as 1.82017 / 46.62, a known glass at the e line:
  only then do all three focal lengths follow (to 0.02 %) and the image stays in place.
- The indices are those of known glasses at the e line (546.1 nm), so the table is for this line,
  although the patent does not say so.
- The table was read by an AI from the text of the patent and traced before it was taken.
