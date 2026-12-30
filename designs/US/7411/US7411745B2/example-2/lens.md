# Telephoto lens, 12 elements, 195 mm, f/1.84

- lens: US7411745B2/example-2
- source: US7411745B2
- example: Example 2, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- f_number: 1.84
- half_field_deg: 6.27
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Large-aperture-ratio internal focusing
telephoto lens". It has 12 elements with spherical surfaces only. The focal length is 195 mm at
f/1.84, with a half field of 6.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.026 | 18 | 1.49782 / 82.6 | element 1 |
| 2 | -4696.044 | 0.3 | air |  |
| 3 | 87.036 | 22 | 1.49782 / 82.6 | element 2 |
| 4 | -431.253 | 4 | 1.6968 / 55.6 | element 3 |
| 5 | 201.047 | 1 | air |  |
| 6 | 73.272 | 11 | 1.49782 / 82.6 | element 4 |
| 7 | 172.53 | 3 | 1.78797 / 47.5 | element 5 |
| 8 | 39.02 | 18.5 | 1.49782 / 82.6 | element 6 |
| 9 | 426.343 | 19 | air |  |
| 10 | -200 | 3 | 1.48749 / 70.5 | element 7 |
| 11 | 56.795 | 5.2 | air |  |
| 12 | -280.501 | 8 | 1.80384 / 33.9 | element 8 |
| 13 | -36.564 | 3 | 1.64 / 60.1 | element 9 |
| 14 | 49.573 | 14.9728 | air |  |
| 15 | infinity | 1.2 | air | stop |
| 16 | 105.103 | 5 | 1.7481 / 52.3 | element 10 |
| 17 | -85.683 | 2.5 | air |  |
| 18 | -40.904 | 3 | 1.80518 / 25.4 | element 11 |
| 19 | -92.849 | 7 | air |  |
| 20 | -316.419 | 5 | 1.64 / 60 | element 12 |
| 21 | -48.897 | 58.783343 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 58.781 | mm | 0.235 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.126, like the distance of the
  image.
- The space after surface 9, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The spaces are those for an object at infinity. For the closest distance (magnification -0.1260)
  the patent prints 29.0970 and 4.8758 for the two variable spaces, and a back focus of 58.8254.
