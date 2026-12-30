# Afocal zoom attachment, 4 single lenses, 0.7 to 1.4 times

- lens: US3653749A/embodiment
- source: US3653749A
- example: Embodiment of FIG. 2
- type: afocal zoom attachment
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom attachment of only four flat-sided lenses for an 8 mm movie camera, by Ricoh. In front of a
lens of 15.5 mm focal length it makes a zoom lens of 11 to 22 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 1 | 39.078 | 1.368 |
| 2 | 8.6 | 23.281 | 9.565 |
| 3 | 17.6 | 5.936 | 17.91 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.795 | 2.3 | 1.62041 / 60.3 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | infinity | 1 | 1.62374 / 47 | element 2 |
| 4 | 28.227 | d4 | air |  |
| 5 | 29.995 | 2 | 1.62041 / 60.3 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | 1.62374 / 47 | element 4 |
| 8 | 50.02 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification | position 1, small angles | 0.717 |  | 0.012189 | printed | table of the power M |
| magnification_2 | angular magnification | position 2, small angles | 1 |  | 0.017 | printed | table of the power M |
| magnification_3 | angular magnification | position 3, small angles | 1.423 |  | 0.005692 | printed | table of the power M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnifications come out at 0.710, 0.984 and 1.417, up to 1.6 % below the printed ones. With
  the camera lens of 15.5 mm that gives 11.0 to 22.0 mm, exactly the range that the patent names,
  and the light leaves parallel at all three positions. So the table is taken as right and the
  printed powers as rounded.
- The spaces d2, d4 and d6 add up to the printed 41.446 mm at every position.
- Aperture: with the camera lens behind it, f/1.8 is printed.
- There is no image. The last thickness, 10 mm, only gives the drawing an end.
- The table was read by an AI from the text of the patent and traced before it was taken.
