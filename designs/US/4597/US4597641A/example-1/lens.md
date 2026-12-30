# Copying zoom lens, -1.41 to -0.64 times, 227 mm, F/6, 7 lenses

- lens: US4597641A/example-1
- source: US4597641A
- example: Example 1, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 227.218
- f_number: 6.0
- magnification: -1.41 to -0.64
- wavelength_um: 0.5461
- reading: AI

## Description

A copying machine lens with variable magnification, by Asahi Kogaku. The document and the drum stay
where they are. The whole lens moves and the space between its two groups changes, five lenses in
front and two behind. From the patent "Variable-power copying lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), as the patent says.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number 6 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d10 | d14 |
|---|---|---|---|---|
| 1 | -1.41 | 356.865 | 13.92 | 472.74 |
| 2 | -1 | 430.536 | 5 | 407.992 |
| 3 | -0.64 | 535.6 | 20.28 | 287.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.668 | 6.97 | 1.62287 / 60.3 |  |
| 2 | 142.646 | 2.47 | air |  |
| 3 | -1271.968 | 3 | 1.54345 / 47.2 |  |
| 4 | 48.599 | 9.99 | air |  |
| 5 | 69.878 | 7.06 | 1.67000 / 48.3 |  |
| 6 | -127.66 | 8.43 | air |  |
| 7 | -60.312 | 2.5 | 1.62409 / 36.3 |  |
| 8 | 112.013 | 8.83 | air |  |
| 9 | -806.748 | 9.26 | 1.65141 / 53.0 |  |
| 10 | -57.89 | d10 | air |  |
| 11 | -87.535 | 7.66 | 1.61686 / 37.0 |  |
| 12 | -48.72 | 4.76 | air |  |
| 13 | -47.979 | 4 | 1.70557 / 41.2 |  |
| 14 | -114.707 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 227.218 | mm | 0.45 | printed | head of the table, f_max |
| magnification_3 | magnification | position 3 | -0.64 |  | 0.002 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the space d10 only for its two ends, 5 and 20.28. The object and image distances
  are calculated for a constant length from object to image. With 5 at a magnification of -1 the
  same length returns at -0.64 with 20.26, so the printed table is right. d10 at -1.41 is calculated
  in the same way.
- The table was read by an AI from the text of the patent and traced before it was taken.
