# Camera lens, 11 elements, 45.042 mm, f/2.83

- lens: US5936779A/embodiment-9
- source: US5936779A
- example: Embodiment 9 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 45.042 to 50.823
- f_number: 2.83
- half_field_deg: 14.065
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system". It has 11 elements with
spherical surfaces only. The focal length is 45.042 to 50.823 mm at f/2.83, with a half field of
14.065 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d18 | d26 |
|---|---|---|---|---|---|---|
| 1 | 45.042 | infinity | 2.83 | 14.065 | 11.1791 | 2.5318 |
| 2 | 45.325 | 4493.6937 | 2.83 | not given | 12.4568 | 2.531675 |
| 3 | 45.987 | 1345 | 2.83 | not given | 15.3845 | 2.532377 |
| 4 | 47.931 | 440 | 2.83 | not given | 23.5175 | 2.534278 |
| 5 | 50.823 | 220 | 2.83 | not given | 34.4631 | 2.539065 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.8021 | 10.05 | 1.71615 / 53.84 | element 1 |
| 2 | 238.628 | 0.15 | air |  |
| 3 | 24.4769 | 4.265 | 1.48915 / 70.2 | element 2 |
| 4 | 17.4158 | 6.739 | air |  |
| 5 | -131.6 | 3.122 | 1.76167 / 27.51 | element 3 |
| 6 | 18.0712 | 6.925 | air |  |
| 7 | -777.9072 | 6 | 1.48915 / 70.2 | element 4 |
| 8 | 26.127 | 3.55 | 1.85504 / 23.78 | element 5 |
| 9 | infinity | 5.5 | air |  |
| 10 | infinity | 8.554 | air | stop |
| 11 | -51.5023 | 8 | 1.48915 / 70.2 | element 6 |
| 12 | -21.7746 | 2.77 | 1.72733 / 29.23 | element 7 |
| 13 | -40.3016 | 7.247 | air |  |
| 14 | -67.8304 | 1.996 | 1.81077 / 40.95 | element 8 |
| 15 | 54.5438 | 6.45 | 1.48915 / 70.2 | element 9 |
| 16 | -34.3833 | 0.15 | air |  |
| 17 | 71.6619 | 7.466 | 1.49845 / 81.61 | element 10 |
| 18 | -46.2821 | d18 | air |  |
| 19 | 59.3408 | 7.224 | 1.48915 / 70.2 | element 11 |
| 20 | infinity | 2.7 | air |  |
| 21 | infinity | 5.26 | air |  |
| 22 | infinity | 47 | 1.57124 / 56.33 | glass block |
| 23 | infinity | 1 | 1.51825 / 64.15 | glass block |
| 24 | infinity | 2.91 | air |  |
| 25 | infinity | 0.9 | 1.52736 / 64.55 | glass block |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.042 | mm | 0.18 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last glass block is the prism or filter in front of the picture; everything is listed as plane
  plates.
- Space 14 is printed as "1996"; it is 1.996.
- The space 18 changes for focusing; the object distances are printed and counted from surface 1.
  The image then stays in the same place.
- The table was read by an AI from the text of the patent and traced before it was taken.
