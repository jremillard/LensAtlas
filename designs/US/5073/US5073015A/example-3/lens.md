# Zoom projection lens, 7 elements, 23.5 to 44.8 mm, f/6.5 to 4.3

- lens: US5073015A/example-3
- source: US5073015A
- example: TABLE 3 (Example 3) in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.5 to 44.8
- f_number: 6.5 to 4.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta that enlarges microfilm onto the screen of a reader or printer, 18 to 36
times. The table runs from the screen to the film. It has seven elements and a glass plate over the
film. The focal length is 23.5 to 44.8 mm at f/4.3 to f/6.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 5.5 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 44.8 | 858.29 | 6.5 | 1.5 | 23.3 | 0.1896979 |
| 2 | 35.2 | 865.97 | 5.5 | 5.6 | 17.2 | 0.06886931 |
| 3 | 23.5 | 857.1 | 4.3 | 15 | 10.1 | 0.07821822 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.33 | 1 | 1.7856 / 42.8 | element 1 |
| 2 | 14.22 | 1 | air |  |
| 3 | 15.42 | 2 | 1.6734 / 29.3 | element 2 |
| 4 | 99.71 | d4 | air |  |
| 5 | 32.5 | 2.2 | 1.717 / 47.9 | element 3 |
| 6 | -70.42 | 0.2 | air |  |
| 7 | 9.86 | 2.5 | 1.6584 / 50.9 | element 4 |
| 8 | 37.8 | 0.5 | air |  |
| 9 | -118.78 | 2 | 1.8052 / 25.4 | element 5 |
| 10 | 9.24 | 2 | air |  |
| 11 | 25.41 | 5 | 1.5762 / 41.4 | element 6 |
| 12 | -15.48 | 11 | air |  |
| 13 | -24.52 | 1.4 | 1.618 / 63.4 | element 7 |
| 14 | 157.92 | d14 | air |  |
| 15 | infinity | 3 | 1.5168 / 64.2 | glass plate on the film |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.8 | mm | 0.179 | printed | TABLE 3 (Example 3) in text.md |
| f_2 | focal length | position 2 | 35.2 | mm | 0.141 | printed | TABLE 3 (Example 3) in text.md |
| f_3 | focal length | position 3 | 23.5 | mm | 0.094 | printed | TABLE 3 (Example 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnifications are printed (18, 23.7 and 36 times). The distances to the screen are not; they
  are calculated so that these magnifications come out. The film lies against the back of the glass
  plate: the image then falls within 0.19 mm of the last surface, so the last thickness is close to
  0 and may be negative.
- Stop: the patent only names this space as the place of the diaphragm.
- The spaces are printed with one decimal only.
- The table was read by an AI from the text of the patent and traced before it was taken.
