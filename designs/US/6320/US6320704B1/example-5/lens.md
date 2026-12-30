# Camera lens, 6 elements, 100 mm, f/5

- lens: US6320704B1/example-5
- source: US6320704B1
- example: Example 5 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 18.9
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/5, with a half field of 18.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 603.163 from surface 1.
- Stop: 4.3855 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.515 | 8.771 | 1.5924 / 68.3 | element 1 |
| 2 | 84.233 | 0 | air |  |
| 3 | 84.233 | 3.132 | 1.54814 / 45.8 | element 2 |
| 4 | 20.095 | 2.148 | air |  |
| 5 | 55.288 | 3.759 | 1.62041 / 60.3 | element 3 |
| 6 | 142.34 | 8.771 | air |  |
| 7 | -32.324 | 5.179 | 1.62041 / 60.3 | element 4 |
| 8 | -22.106 | 2.147 | air |  |
| 9 | -15.329 | 2.005 | 1.54814 / 45.8 | element 5 |
| 10 | -67.779 | 2.374 | air |  |
| 11 | -77.719 | 7.16 | 1.5924 / 68.3 | element 6 |
| 12 | -23.011 | 94.46349 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 1 is printed as 1.5429. The glass GFK-68 has 1.5924, as printed for surface
  11, and gives the printed focal length.
- The patent prints the magnification, -0.18898, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
