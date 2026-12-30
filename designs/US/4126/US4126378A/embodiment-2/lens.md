# Camera lens, 7 elements, 100 mm, f/5.6

- lens: US4126378A/embodiment-2
- source: US4126378A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 2.475
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system having an
improved focusing capability". It has 7 elements with spherical surfaces only. The focal length is
100 mm at f/5.6, with a half field of 2.475 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.85 | 3.3 | 1.4875 / 70.1 | element 1 |
| 2 | -54.729 | 1.5 | air |  |
| 3 | -45.578 | 0.7 | 1.74 / 37.5 | element 2 |
| 4 | 173.449 | 1.5 | air |  |
| 5 | 28.975 | 2.8 | 1.4875 / 70.1 | element 3 |
| 6 | -221.823 | 30 | air |  |
| 7 | -13.911 | 0.4 | 1.6214 / 61.3 | element 4 |
| 8 | 16.666 | 1.5 | 1.5213 / 51.1 | element 5 |
| 9 | 24.071 | 8 | air |  |
| 10 | infinity | 1 | 1.6214 / 61.3 | element 6 |
| 11 | -62.843 | 0.693 | air |  |
| 12 | infinity | 1.5 | 1.5213 / 51.1 | element 7 |
| 13 | -21.723 | 22.207 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 22.207 | mm | 0.12 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is worked out from the printed telephoto ratio (length from the first surface
  to the image divided by the focal length, 0.751).
- For a total distance of 2000 between object and image d9 is 2.469.
- The spherical coefficients of table 4, calculated again from the table, agree at every surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
