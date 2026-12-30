# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US6320704B1/example-3
- source: US6320704B1
- example: Example 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 20.8
- magnification: -0.37795
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/6.3, with a half field of 20.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 339.7 from surface 1.
- Stop: 4.604 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.277 | 8.132 | 1.65844 / 50.8 | element 1 |
| 2 | 112.017 | 0 | air |  |
| 3 | 112.017 | 3.1156 | 1.60342 / 38 | element 2 |
| 4 | 20.454 | 1.869 | air |  |
| 5 | 59.778 | 3.738 | 1.58913 / 61.2 | element 3 |
| 6 | 168.006 | 9.208 | air |  |
| 7 | -34.744 | 4.299 | 1.58913 / 61.2 | element 4 |
| 8 | -22.184 | 1.877 | air |  |
| 9 | -15.596 | 1.994 | 1.60342 / 38 | element 5 |
| 10 | -65.37 | 2.492 | air |  |
| 11 | -75.55 | 6.599 | 1.65844 / 50.8 | element 6 |
| 12 | -23.432 | 114.8587 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 3 is printed as 1.63042. The glass F-5 has 1.60342, as printed for surface 9,
  and gives the printed focal length.
- The patent prints the magnification, -0.37795, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
