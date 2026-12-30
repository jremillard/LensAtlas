# Zoom lens for an underwater camera, 10 elements, 20.6 to 34 mm, f/2.88

- lens: US5490012A/table-3
- source: US5490012A
- example: Table 3 in text.md
- type: zoom lens, underwater
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 34.0001
- f_number: 2.88
- half_field_deg: 39.8 to 25.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens, underwater by Nikon Corporation from the patent "Underwater wide angle zoom lens". It
has 10 elements with spherical surfaces only. The focal length is 20.6 to 34.0001 mm at f/2.88, with
a half field of 39.8 to 25.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 2.88 | 39.8 | 7.379 | 33.8201 | 1 | 38.7614 |
| 2 | 26.5 | 2.88 | not given | 18.2817 | 16.7588 | 7.1585 | 38.7614 |
| 3 | 34.0001 | 2.88 | 25.7 | 22.9688 | 4.5022 | 14.7278 | 38.7615 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | 1.33306 / 54 | water |
| 2 | 126.395 | 12 | 1.5168 / 64.1 | element 1 |
| 3 | 129.21 | d3 | air |  |
| 4 | 140.323 | 5 | 1.6228 / 57 | element 2 |
| 5 | 259.688 | 0.4 | air |  |
| 6 | 47.719 | 2 | 1.79668 / 45.4 | element 3 |
| 7 | 26.4 | 13 | air |  |
| 8 | 440 | 2 | 1.79668 / 45.4 | element 4 |
| 9 | 30.502 | 7 | air |  |
| 10 | 34.225 | 5 | 1.72825 / 28.3 | element 5 |
| 11 | 73.604 | d11 | air |  |
| 12 | 41.123 | 6 | 1.66755 / 42 | element 6 |
| 13 | -78.69 | 2.2 | air |  |
| 14 | 35.572 | 6 | 1.67003 / 47.1 | element 7 |
| 15 | 91.533 | 1.9 | air |  |
| 16 | -30.918 | 7 | 1.86074 / 23 | element 8 |
| 17 | 44.644 | 1.6 | air |  |
| 18 | -70.783 | 4 | 1.744 / 45.1 | element 9 |
| 19 | -32.346 | 0.3 | air |  |
| 20 | 240.02 | 4.2 | 1.76684 / 46.8 | element 10 |
| 21 | -34.785 | d21 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.1 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.7614 | mm | 0.02 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 38.7614 | mm | 0.02 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 34.0001 | mm | 0.136 | printed | Table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 38.7615 | mm | 0.02 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the aperture stop between the two positive lenses at the front of the third group,
  surfaces 13 and 14, and does not print its distance. A second, fixed stop stands in front of the
  third group.
- Surface 1 is not a part of the lens: it is a plane with water behind it, because the object lies
  in water. The surfaces of the patent begin at 2 here.
- The printed focal length is the one on the picture side with water in front.
- The printed field angle is measured in the water. In air in front of surface 1 it corresponds to a
  larger angle (sine times 1.333).
- The table was read by an AI from the text of the patent and traced before it was taken.
