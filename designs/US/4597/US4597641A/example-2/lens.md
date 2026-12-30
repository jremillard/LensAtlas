# Copying zoom lens, -1.41 to -0.64 times, 207 mm, F/6.7, 7 lenses

- lens: US4597641A/example-2
- source: US4597641A
- example: Example 2, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 207.361
- f_number: 6.7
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
- F-number 6.7 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d10 | d14 |
|---|---|---|---|---|
| 1 | -1.41 | 330.58 | 11.85 | 432.82 |
| 2 | -1 | 398.084 | 5 | 372.178 |
| 3 | -0.64 | 493.548 | 16.7 | 265.021 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.168 | 4.23 | 1.60548 / 60.7 |  |
| 2 | 133.789 | 2.16 | air |  |
| 3 | -666.586 | 2.5 | 1.54345 / 47.2 |  |
| 4 | 44.7 | 10.42 | air |  |
| 5 | 69.752 | 5.72 | 1.70346 / 48.1 |  |
| 6 | -118.653 | 7.22 | air |  |
| 7 | -55.07 | 2.25 | 1.62409 / 36.3 |  |
| 8 | 105.47 | 7.19 | air |  |
| 9 | -538.83 | 7.41 | 1.66152 / 50.9 |  |
| 10 | -52.737 | d10 | air |  |
| 11 | -95.041 | 6.96 | 1.61686 / 37.0 |  |
| 12 | -44.695 | 4.06 | air |  |
| 13 | -43.275 | 4 | 1.70557 / 41.2 |  |
| 14 | -130.527 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 207.361 | mm | 0.41 | printed | head of the table, f_max |
| magnification_3 | magnification | position 3 | -0.64 |  | 0.002 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the space d10 only for its two ends, 5 and 16.7. The object and image distances
  are calculated for a constant length from object to image. With 5 at a magnification of -1 the
  same length returns at -0.64 with 16.70, so the printed table is right. d10 at -1.41 is calculated
  in the same way.
- The table was read by an AI from the text of the patent and traced before it was taken.
