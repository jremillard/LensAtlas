# Zoom projection lens, 7 elements, 23.5 to 44.8 mm, f/7 to 4.9

- lens: US5073015A/example-4
- source: US5073015A
- example: TABLE 4 (Example 4) in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.5 to 44.8
- f_number: 7 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta that enlarges microfilm onto the screen of a reader or printer, 18 to 36
times. The table runs from the screen to the film. It has seven elements and a glass plate over the
film. The focal length is 23.5 to 44.8 mm at f/4.9 to f/7.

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
| 1 | 44.8 | 855.53 | 7 | 1.5 | 24.4 | -0.002791569 |
| 2 | 33.2 | 859.8 | 5.8 | 6.3 | 17 | 0.08547752 |
| 3 | 23.5 | 854.64 | 4.9 | 14.1 | 11.2 | -0.03593577 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.39 | 1 | 1.7856 / 42.8 | element 1 |
| 2 | 13.24 | 1 | air |  |
| 3 | 14.63 | 2 | 1.6733 / 29.2 | element 2 |
| 4 | 71.38 | d4 | air |  |
| 5 | 29.2 | 2.2 | 1.7883 / 47.3 | element 3 |
| 6 | -71.67 | 0.2 | air |  |
| 7 | 10.02 | 2.5 | 1.6935 / 50.2 | element 4 |
| 8 | 41.18 | 0.5 | air |  |
| 9 | -216.83 | 2 | 1.8051 / 25.4 | element 5 |
| 10 | 8.77 | 2 | air |  |
| 11 | 33.14 | 5 | 1.5656 / 43 | element 6 |
| 12 | -14.79 | 8 | air |  |
| 13 | -24.47 | 1.4 | 1.618 / 63.3 | element 7 |
| 14 | 87.91 | d14 | air |  |
| 15 | infinity | 3 | 1.5168 / 64.2 | glass plate on the film |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.8 | mm | 0.179 | printed | TABLE 4 (Example 4) in text.md |
| f_2 | focal length | position 2 | 33.2 | mm | 0.133 | printed | TABLE 4 (Example 4) in text.md |
| f_3 | focal length | position 3 | 23.5 | mm | 0.094 | printed | TABLE 4 (Example 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnifications are printed (18, 25 and 36 times). The distances to the screen are not; they
  are calculated so that these magnifications come out. The film lies against the back of the glass
  plate: the image then falls within 0.09 mm of the last surface, so the last thickness is close to
  0 and may be negative.
- Stop: the patent only names this space as the place of the diaphragm.
- The spaces are printed with one decimal only.
- The table was read by an AI from the text of the patent and traced before it was taken.
