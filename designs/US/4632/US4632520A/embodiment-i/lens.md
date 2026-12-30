# Camera lens, 4 elements, 100 mm, f/5.6

- lens: US4632520A/embodiment-i
- source: US4632520A
- example: Embodiment I, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Plastic objective lens system adapted
for correction for temperature". It has 4 elements with spherical surfaces only. The focal length is
100 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.516 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.772 | 4.001 | 1.49 / 57.2 | element 1 |
| 2 | -45.193 | 0.766 | air |  |
| 3 | -35.673 | 1.302 | 1.537 / 45 | element 2 |
| 4 | 80.6303 | 7.032 | air |  |
| 5 | -80.63 | 1.302 | 1.537 / 45 | element 3 |
| 6 | 35.6733 | 0.766 | air |  |
| 7 | 45.193 | 4.001 | 1.49 / 57.2 | element 4 |
| 8 | -31.772 | 91.216933 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The stop S lies between the second and the third lens (text and FIG. 1). The place within this
  space is not printed. The lens is symmetric, so the middle is used.
- At the magnification of 1:1 our calculation gives a distance of 401.61 mm from object to image;
  TABLE 1 prints 401.60.
