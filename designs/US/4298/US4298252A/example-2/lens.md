# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US4298252A/example-2
- source: US4298252A
- example: Example 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Rear stop type lens system". It has 4
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- All lengths are given for a shortest focal length of 1.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.36347 | 0.105 | 1.77252 / 49.6 | element 1 |
| 2 | 2.05592 | 0.026 | air |  |
| 3 | infinity | 0.034 | 1.68893 / 31.1 | element 2 |
| 4 | 0.78789 | 0.034 | air |  |
| 5 | -1.23592 | 0.02 | 1.68893 / 31.1 | element 3 |
| 6 | 0.35324 | 0.034 | air |  |
| 7 | 0.68532 | 0.101 | 1.7859 / 44 | element 4 |
| 8 | -0.68532 | 0.03 | air |  |
| 9 | infinity | 0.7402188 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0077 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The iris stands behind the last lens at the printed distance and is entered as surface 9. The
  patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
