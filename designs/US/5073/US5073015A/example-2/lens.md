# Zoom projection lens, 7 elements, 23.4 to 44.8 mm, f/7 to 4.9

- lens: US5073015A/example-2
- source: US5073015A
- example: TABLE 2 (Example 2) in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.4 to 44.8
- f_number: 7 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta that enlarges microfilm onto the screen of a reader or printer, 18 to 36
times. The table runs from the screen to the film. It has seven elements and a glass plate over the
film. The focal length is 23.4 to 44.8 mm at f/4.9 to f/7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 4 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 44.8 | 849.75 | 7 | 1.5 | 27.5 | -0.006205939 |
| 2 | 33.2 | 852.94 | 5.8 | 7.1 | 19.8 | -0.01744846 |
| 3 | 23.4 | 849.76 | 4.9 | 16.1 | 13.6 | -0.004867207 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.87 | 1 | 1.7856 / 42.8 | element 1 |
| 2 | 14.46 | 1 | air |  |
| 3 | 15.52 | 2 | 1.6734 / 29.3 | element 2 |
| 4 | 98.94 | d4 | air |  |
| 5 | 40.76 | 2.2 | 1.7883 / 47.3 | element 3 |
| 6 | -75.79 | 0.2 | air |  |
| 7 | 10.26 | 2.5 | 1.6935 / 50.3 | element 4 |
| 8 | 41.1 | 0.5 | air |  |
| 9 | -116.12 | 2 | 1.8052 / 25.4 | element 5 |
| 10 | 9.95 | 2 | air |  |
| 11 | 22.85 | 5 | 1.5657 / 43 | element 6 |
| 12 | -16.6 | 8 | air |  |
| 13 | -12.6 | 1.4 | 1.618 / 63.4 | element 7 |
| 14 | -29.8 | d14 | air |  |
| 15 | infinity | 3 | 1.5168 / 64.2 | glass plate on the film |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.8 | mm | 0.179 | printed | TABLE 2 (Example 2) in text.md |
| f_2 | focal length | position 2 | 33.2 | mm | 0.133 | printed | TABLE 2 (Example 2) in text.md |
| f_3 | focal length | position 3 | 23.4 | mm | 0.0936 | printed | TABLE 2 (Example 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnifications are printed (18, 25 and 36 times). The distances to the screen are not; they
  are calculated so that these magnifications come out. The film lies against the back of the glass
  plate: the image then falls within 0.02 mm of the last surface, so the last thickness is close to
  0 and may be negative.
- Stop: the patent only names this space as the place of the diaphragm.
- The spaces are printed with one decimal only.
- The table was read by an AI from the text of the patent and traced before it was taken.
