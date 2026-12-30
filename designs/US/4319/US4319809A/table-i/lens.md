# Copying lens 1:1, 10 elements, f/2.5

- lens: US4319809A/table-i
- source: US4319809A
- example: TABLE I, in text.md
- type: copying lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.5
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A symmetrical lens that images a flat original at its own size, by the US Navy: five elements in
front of the stop and the same five turned round behind it. The original lies on a glass plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter 3.18.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51680 / 64.17 | glass plate |
| 2 | infinity | 9.74 | air |  |
| 3 | 5.6335 | 1.195 | 1.65160 / 58.52 |  |
| 4 | -42.35 | 0.05 | air |  |
| 5 | 3.485 | 1.175 | 1.65160 / 58.52 |  |
| 6 | 22.772 | 0.25 | 1.61340 / 44.30 |  |
| 7 | 2.0797 | 0.12 | air |  |
| 8 | 3.1449 | 1.057 | 1.62041 / 60.33 |  |
| 9 | -3.326 | 0.25 | 1.61340 / 44.30 |  |
| 10 | 3.0877 | 0.0945 | air |  |
| 11 | infinity | 0.0945 | air | stop |
| 12 | -3.0877 | 0.25 | 1.61340 / 44.30 |  |
| 13 | 3.326 | 1.057 | 1.62041 / 60.33 |  |
| 14 | -3.1449 | 0.12 | air |  |
| 15 | -2.0797 | 0.25 | 1.61340 / 44.30 |  |
| 16 | -22.772 | 1.175 | 1.65160 / 58.52 |  |
| 17 | -3.48 | 0.05 | air |  |
| 18 | 42.35 | 1.195 | 1.65160 / 58.52 |  |
| 19 | -5.6335 | 10.00955 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.01 | printed | title, "1:1" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table says "f = 100", but its numbers give a focal length of 7.94. With the original on the
  outer face of the glass plate they give the magnification -1 of the title, so the table fits
  together and only the scale differs. The entrance pupil is the focal length divided by the printed
  f/2.5. The unit is not printed. It could be inches; mm are used here.
- The radius of surface 16 is printed as -3.480, that of its twin (surface 5) as 3.4850.
- The stop is in the middle of the space; the table only has the word STOP there.
- The table was read by an AI from the text of the patent and traced before it was taken.
