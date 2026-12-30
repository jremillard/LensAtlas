# Camera lens, 5 elements, f/3.049

- lens: US10437039B2/example-13
- source: US10437039B2
- example: Example 13, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 3.049
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image-acquisition apparatus". It has 5
elements with spherical surfaces only. The patent prints no focal length; the table gives 0.637 mm
at f/3.049.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 12.7 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3589 | 1.88815 / 40.52 | element 1 |
| 2 | 0.6676 | 0.3596 | air |  |
| 3 | infinity | 0.0431 | air |  |
| 4 | infinity | 0.5975 | air |  |
| 5 | 56.6651 | 0.5606 | 1.88815 / 40.52 | element 2 |
| 6 | -2.1468 | 0.1961 | air |  |
| 7 | infinity | 0.0405 | air |  |
| 8 | infinity | 0.7367 | 1.83932 / 36.92 | element 3 |
| 9 | -2.2285 | 0.158 | air |  |
| 10 | 3.4892 | 0.8614 | 1.73234 / 54.45 | element 4 |
| 11 | -0.8879 | 0.3015 | 1.93429 / 18.74 | element 5 |
| 12 | -3.0066 | 0.1233 | air |  |
| 13 | infinity | 0.3511 | 1.51564 / 74.74 |  |
| 14 | infinity | 0.1183 | air |  |
| 15 | infinity | 0.6556 | 1.51825 / 63.93 |  |
| 16 | infinity | 0.437 | 1.6135 / 50.2 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface of the table | object at 12.7 mm | 0.437 | mm | 0.013 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 0.637 mm follows from the table.
- The f-number is from Table 1 of the patent. The focal lengths of the two groups there, -0.752 mm
  and 1.239 mm, and their ratios to the focal length agree with the table.
