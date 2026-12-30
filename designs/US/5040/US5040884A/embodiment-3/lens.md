# Reproduction lens, 7 elements, 43 mm, f/3.5

- lens: US5040884A/embodiment-3
- source: US5040884A
- example: Embodiment 3 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43
- f_number: 3.5
- half_field_deg: 19.4
- magnification: -0.112
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Reading lens system for use in scanner".
It has 7 elements with spherical surfaces only. The focal length is 43 mm at f/3.5, with a half
field of 19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 404.6681 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image
  of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.114 | 6.904 | 1.816 / 46.62 | element 1 |
| 2 | 80.068 | 1.81 | 1.84666 / 23.89 | element 2 |
| 3 | 31.795 | 0.5 | air |  |
| 4 | 12.438 | 1.978 | 1.84666 / 23.89 | element 3 |
| 5 | 9.375 | 3.988 | air |  |
| 6 | infinity | 6.168 | air | stop |
| 7 | -8.351 | 1.589 | 1.84666 / 23.89 | element 4 |
| 8 | -10.423 | 0.5 | air |  |
| 9 | -67.589 | 2.394 | 1.84666 / 23.89 | element 5 |
| 10 | 317.465 | 5.794 | 1.816 / 46.62 | element 6 |
| 11 | -19.657 | 27.708 | air |  |
| 12 | infinity | 0.7 | 1.51633 / 64.15 | element 7 |
| 13 | infinity | 1.277198 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Embodiment 3 in text.md |
| f12 | focal length of the cemented first component | surfaces 1 to 3 | 40.875 | mm | 0.08 | printed | f/f12 = 1.052 of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification -0.112. The last thickness is the
  paraxial image of that object.
- The patent prints r7 = -8.315. This is probably a misprint for -8.351 (two digits exchanged): the
  focal length is then 42.995 instead of 43.310, and the image is as sharp over the field as in
  Embodiment 4. Of all single changes of a digit no other one gives both the focal length and this
  sharpness.
- The table was read by an AI from the text of the patent and traced before it was taken.
