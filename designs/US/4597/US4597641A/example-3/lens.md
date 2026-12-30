# Copying zoom lens, -1.41 to -0.64 times, 208 mm, F/6.7, 7 lenses

- lens: US4597641A/example-3
- source: US4597641A
- example: Example 3, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 207.741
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
| 1 | -1.41 | 330.623 | 10.29 | 431.982 |
| 2 | -1 | 398.003 | 2 | 372.895 |
| 3 | -0.64 | 494.014 | 16.18 | 262.722 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.915 | 5.5 | 1.64254 / 60.1 |  |
| 2 | 137.919 | 3.02 | air |  |
| 3 | -767.423 | 2.5 | 1.59911 / 39.2 |  |
| 4 | 47.434 | 11.53 | air |  |
| 5 | 73.483 | 5.57 | 1.80401 / 42.2 |  |
| 6 | -128.317 | 7.07 | air |  |
| 7 | -60.754 | 2.25 | 1.65407 / 39.4 |  |
| 8 | 98.491 | 8.56 | air |  |
| 9 | -443.401 | 6.5 | 1.64254 / 60.1 |  |
| 10 | -55.939 | d10 | air |  |
| 11 | -99.604 | 6.7 | 1.59911 / 39.2 |  |
| 12 | -44.025 | 3.17 | air |  |
| 13 | -43.207 | 4 | 1.70557 / 41.2 |  |
| 14 | -125.083 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 207.741 | mm | 0.42 | printed | head of the table, f_max |
| magnification_3 | magnification | position 3 | -0.64 |  | 0.002 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the space d10 only for its two ends, 2 and 16.18. The object and image distances
  are calculated for a constant length from object to image. With 2 at a magnification of -1 the
  same length returns at -0.64 with 16.19, so the printed table is right. d10 at -1.41 is calculated
  in the same way.
- The table was read by an AI from the text of the patent and traced before it was taken.
