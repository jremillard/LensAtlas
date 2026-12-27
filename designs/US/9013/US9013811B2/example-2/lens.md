# Camera lens, 4 elements, 6.618 mm

- lens: US9013811B2/example-2
- source: US9013811B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.618
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus using the
same". It has 4 elements with spherical surfaces only. The focal length is 6.618 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2857 | 1.972 | 1.48749 / 70.23 | element 1 |
| 2 | 2.7714 | 1.001 | air |  |
| 3 | infinity | 2.372 | air |  |
| 4 | 6.0035 | 1.944 | 1.7725 / 49.6 | element 2 |
| 5 | -12.3259 | 0.756 | air |  |
| 6 | 48.845 | 0.6 | 1.6336 / 23.59 | element 3 |
| 7 | 3.8759 | 0.269 | air |  |
| 8 | 5.5625 | 1.803 | 1.53391 / 55.96 | element 4 |
| 9 | -7.3751 | 6.657 | air |  |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.03834 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6178 | mm | 0.0265 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.4728 | mm | 0.0598 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.4794 | mm | 0.0438 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.7054 | mm | 0.0536 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.2418 | mm | 0.0499 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.4866 | mm | 0.0299 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 7.52498). The patent means something else, or the number was misread.
