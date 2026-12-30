# Telephoto lens with rear converter, 7 elements, 70 mm, f/5.6

- lens: US4749263A/embodiment-1
- source: US4749263A
- example: Embodiment 1 (Table 1) in text.md
- type: telephoto lens with rear converter
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 70
- f_number: 5.6
- half_field_deg: 8.8
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens with rear converter by Minolta Camera Kabushiki Kaisha from the patent "Rear
conversion lens system". It has 7 elements with spherical surfaces only. The focal length is 70 mm
at f/5.6, with a half field of 8.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.751 | 3.826 | 1.7885 / 45.7 | element 1 |
| 2 | 34.311 | 0.9 | air |  |
| 3 | -58.87 | 2.247 | 1.6727 / 32.2 | element 2 |
| 4 | 11.206 | 1.078 | air |  |
| 5 | 56.3 | 1.061 | 1.65446 / 33.7 | element 3 |
| 6 | 10.264 | 4.162 | 1.805 / 41 | element 4 |
| 7 | -28.811 | 1.2 | air |  |
| 8 | infinity | 1.2 | air | stop |
| 9 | -147.897 | 1.574 | 1.52584 / 52.1 | element 5 |
| 10 | -13.842 | 1.399 | air |  |
| 11 | -12.34 | 0.944 | 1.78831 / 47.3 | element 6 |
| 12 | 9.542 | 2.086 | 1.85 / 40.5 | element 7 |
| 13 | 227.137 | 41.85089 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | Embodiment 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The 35 mm f/2.8 lens with the 2 times converter behind it (surfaces 9 and up). The table prints f*
  = 140 mm: that is the focal length of a camera lens that gives the same print, because only half
  of the picture is enlarged. The true focal length is 35 mm times 2.
- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the Abbe number of surface 11 is 47.3, not 37.3. The patent prints 37.3.
  Of 68 patents in LensAtlas with this index, 56 print an Abbe number within 0.25 of 47.3. The focus
  for blue and red light (486 and 656 nm) then differs by 0.47 % of the focal length instead of 1.8
  %.
