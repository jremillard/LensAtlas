# Projection television lens, 134.08 mm F/1.18

- lens: US4603950A/embodiment-2
- source: US4603950A
- example: Second embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 134.08
- f_number: 1.18
- half_field_deg: 22.8
- magnification: -0.108225
- wavelength_um: 0.531
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on a big screen, by Nippon Kogaku (Nikon). It
has four plastic lenses. Three of them are aspheric, and the last one, close to the tube, flattens
the field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 531 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. K here is smaller by 1.

## System

- Object at a distance of 1437.2129 from surface 1.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.836 | 10 | 1.49397 | asphere |
| 2 | 830.02 | 60 | air |  |
| 3 | 119.15 | 10 | 1.49397 | asphere |
| 4 | 166.558 | 32 | air |  |
| 5 | 152.31 | 22 | 1.49397 |  |
| 6 | -150.573 | 87 | air | asphere |
| 7 | -50.148 | 6 | 1.49397 | asphere |
| 8 | -1000 | 5 | air |  |
| 9 | infinity | 10 | 1.51953 | face plate of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.255398E-08 | -6.631743E-12 | 2.421203E-15 | -4.982642E-19 |
| 3 | 0 | -9.678115E-08 | 7.935195E-12 | -9.401774E-15 | 7.31513E-19 |
| 6 | -3.5 | -4.548829E-08 | -1.385337E-11 | 2.155369E-15 | -3.659516E-19 |
| 7 | -1 | -2.067195E-07 | -1.038184E-10 | 1.031064E-14 | -7.903129E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.08 | mm | 0.536 | printed | table |
| bf | distance from surface 9 to the image | paraxial | 10 | mm | 0.1 | printed | d9, the thickness of the face plate |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text only says that the second lens lies at or near the entrance pupil, seen from the
  screen. So its front, surface 3, is the best guess.
- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- Asphere of surface 1: the patent prints C8 = 0.2421203 x 10^-4. That is a misprint for 10^-14, the
  size of the other embodiments: with it the light on the axis meets in one point.
- The patent prints the magnification as 9.24, from the tube to the screen. Here the light comes
  from the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
