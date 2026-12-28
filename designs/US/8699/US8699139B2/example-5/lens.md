# Telephoto lens, 17 elements, 145.345 mm, f/2.5

- lens: US8699139B2/example-5
- source: US8699139B2
- example: Practical Example 5, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 145.345
- f_number: 2.5
- half_field_deg: 7.83
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 145.345 mm at f/2.5, with a half field of 7.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.832 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 704.229 | 9.097 | 1.80611 / 40.73 | element 1 |
| 2 | 173.052 | 3.331 | air |  |
| 3 | 174.326 | 24.748 | 1.618 / 63.39 | element 2 |
| 4 | -660.394 | 6.801 | air |  |
| 5 | 162.677 | 13.897 | 1.497 / 81.6 | element 3 |
| 6 | 578.289 | 113.112 | air |  |
| 7 | 256.321 | 3 | 1.497 / 81.6 | element 4 |
| 8 | 63.705 | 17.391 | air |  |
| 9 | -187.808 | 4.091 | 1.43875 / 94.93 | element 5 |
| 10 | 65.177 | 12.13 | air |  |
| 11 | 73.139 | 6.003 | 1.7859 / 43.93 | element 6 |
| 12 | 113.891 | 11.09 | air |  |
| 13 | -140.96 | 4.5 | 1.62588 / 35.74 | element 7 |
| 14 | 666.353 | 9.661 | air |  |
| 15 | 1683.008 | 7 | 1.883 / 40.8 | element 8 |
| 16 | -166.814 | 4.34 | air |  |
| 17 | -99.373 | 3 | 1.56732 / 42.84 | element 9 |
| 18 | 254.815 | 5.803 | air |  |
| 19 | 2174.596 | 4.246 | 1.834 / 37.34 | element 10 |
| 20 | -280.534 | 2.5 | air |  |
| 21 | 333.386 | 5.813 | 1.834 / 37.34 | element 11 |
| 22 | -213.037 | 1.587 | air |  |
| 23 | infinity | 65.629 | air | stop |
| 24 | -112.728 | 4.5 | 1.7859 / 43.93 | element 12 |
| 25 | 153.446 | 2.994 | air |  |
| 26 | 219.744 | 9.867 | 1.43875 / 94.93 | element 13 |
| 27 | -110.548 | 0.826 | air |  |
| 28 | 119.567 | 12.666 | 1.497 / 81.6 | element 14 |
| 29 | -163.347 | 31.624 | air |  |
| 30 | 144.719 | 4.5 | 1.7859 / 43.93 | element 15 |
| 31 | 72.687 | 5.821 | air |  |
| 32 | 82.494 | 10 | 1.497 / 81.6 | element 16 |
| 33 | -342.638 | 6.976 | air |  |
| 34 | 265.343 | 10 | 1.497 / 81.6 | element 17 |
| 35 | -552.865 | 35.63 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 145.345 | mm | 0.581 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.0727 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 7.832 deg | 20 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.0600685): the file puts the object at infinity (focus 0.06);
  with the printed d0 = 45000 the table focuses at 0.52, near the printed 0.5.
