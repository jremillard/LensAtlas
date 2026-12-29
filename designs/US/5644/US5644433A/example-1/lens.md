# Zoom lens, 9 elements, 3.79 to 14.3 mm, f/2.68 to 5.67

- lens: US5644433A/example-1
- source: US5644433A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 3.79 to 14.3
- f_number: 2.68 to 5.67
- half_field_deg: not given
- magnification: -0.0953 to -0.3793
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 3.79 to 14.3 mm at f/2.68 to 5.67. It is used at a
magnification of -0.0953 to -0.3793. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 18.6 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | d2 | d10 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 3.79 | 2.68 | not given | 7.301 | 21.956 | 1.049 | 0.0640188 |
| 2 | 14.3 | 5.67 | not given | 3.398 | 6.763 | 20.145 | 0.01085502 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 2.2 | 1.492 / 57.5 | element 1 |
| 2 | 124 | d2 | air |  |
| 3 | 25.87554 | 2.353328 | 1.847 / 23.8 | element 2 |
| 4 | 200.36274 | 0.2 | air |  |
| 5 | 28.98901 | 0.7 | 1.833895 / 43.0939 | element 3 |
| 6 | 7.76657 | 2.112891 | air |  |
| 7 | 54.8695 | 0.7 | 1.817417 / 44.577 | element 4 |
| 8 | 7.58091 | 0.605597 | air |  |
| 9 | 7.52511 | 2.192843 | 1.847 / 23.8 | element 5 |
| 10 | 12.39245 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 6.58226 | 3.600824 | 1.807472 / 45.5542 | element 6 |
| 13 | -14.58019 | 0.292686 | air |  |
| 14 | -8.40297 | 4.474172 | 1.755798 / 27.0101 | element 7 |
| 15 | 4.90078 | 1.428274 | air |  |
| 16 | 9.54625 | 1.695921 | 1.831278 / 42.0646 | element 8 |
| 17 | -21.37144 | d17 | air |  |
| 18 | 8.94746 | 1.688614 | 1.516 / 64.2 | element 9 |
| 19 | 111.46536 | 0.600074 | air |  |
| 20 | infinity | 3.9 | 1.516 / 64.2 |  |
| 21 | infinity | 2.337806 | air |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.79 | mm | 0.0152 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.3 | mm | 0.0572 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
- Stop: the text puts it between the second and the third lens group; surface 11 is the plane
  surface there.
