# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US6320704B1/example-1
- source: US6320704B1
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 20.9
- magnification: -0.37795
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/6.3, with a half field of 20.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 341.84 from surface 1.
- Stop: 4.556 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.041 | 7.85 | 1.62041 / 60.3 | element 1 |
| 2 | 150.405 | 0 | air |  |
| 3 | 150.405 | 2 | 1.6134 / 44.3 | element 2 |
| 4 | 18.996 | 1.875 | air |  |
| 5 | 47.703 | 3.749 | 1.63854 / 55.5 | element 3 |
| 6 | 114.175 | 9.112 | air |  |
| 7 | -35.279 | 4.077 | 1.63854 / 55.5 | element 4 |
| 8 | -22.741 | 1.872 | air |  |
| 9 | -15.092 | 1.999 | 1.6134 / 44.3 | element 5 |
| 10 | -98.416 | 0.694 | air |  |
| 11 | -104.915 | 7.43 | 1.62041 / 60.3 | element 6 |
| 12 | -21.281 | 117.0142 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 1 is printed as 20.041. Only 22.041 gives the printed focal length and f1/f6
  = 0.977.
- The patent prints the magnification, -0.37795, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
