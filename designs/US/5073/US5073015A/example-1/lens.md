# Zoom projection lens, 7 elements, 23.3 to 44.6 mm, f/6.5 to 4.3

- lens: US5073015A/example-1
- source: US5073015A
- example: TABLE 1 (Example 1) in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.3 to 44.6
- f_number: 6.5 to 4.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta that enlarges microfilm onto the screen of a reader or printer, 18 to 36
times. The table runs from the screen to the film. It has seven elements and a glass plate over the
film. The focal length is 23.3 to 44.6 mm at f/4.3 to f/6.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d4 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 44.6 | 842.35 | 6.5 | 2.1 | 22.8 | -0.186236 |
| 2 | 33 | 846.91 | 5.3 | 8.5 | 15.2 | -0.08716421 |
| 3 | 23.3 | 842.06 | 4.3 | 18.9 | 9.1 | -0.06604081 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -178.16 | 1 | 1.7883 / 47.3 | element 1 |
| 2 | 15 | 1.6 | air |  |
| 3 | 16.24 | 2.7 | 1.683 / 31.5 | element 2 |
| 4 | 50.96 | d4 | air |  |
| 5 | 18.26 | 2.2 | 1.67 / 47.2 | element 3 |
| 6 | 288.26 | 0.4 | air |  |
| 7 | 10.96 | 2.5 | 1.72 / 52.1 | element 4 |
| 8 | 23.75 | 0.6 | air |  |
| 9 | 701.39 | 2.2 | 1.8052 / 25.4 | element 5 |
| 10 | 9.24 | 2.5 | air |  |
| 11 | 18.96 | 2.8 | 1.5657 / 43 | element 6 |
| 12 | -23.96 | 0 | air |  |
| 13 | infinity | 13.5 | air | stop |
| 14 | -13.37 | 1.7 | 1.4931 / 83.6 | element 7 |
| 15 | -24.2 | d15 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.2 | glass plate on the film |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.6 | mm | 0.178 | printed | TABLE 1 (Example 1) in text.md |
| f_2 | focal length | position 2 | 33 | mm | 0.132 | printed | TABLE 1 (Example 1) in text.md |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE 1 (Example 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnifications are printed (18, 25 and 36 times). The distances to the screen are not; they
  are calculated so that these magnifications come out. The film lies against the back of the glass
  plate: the image then falls within 0.19 mm of the last surface, so the last thickness is close to
  0 and may be negative.
- The spaces are printed with one decimal only.
- The table was read by an AI from the text of the patent and traced before it was taken.
