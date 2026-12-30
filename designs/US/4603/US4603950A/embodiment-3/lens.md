# Projection television lens, 133.18 mm F/1.17

- lens: US4603950A/embodiment-3
- source: US4603950A
- example: Third embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 133.18
- f_number: 1.17
- half_field_deg: 22.8
- magnification: -0.108696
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

- Object at a distance of 1421.9986 from surface 1.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.849 | 10 | 1.49397 | asphere |
| 2 | 874.182 | 44 | air |  |
| 3 | 119.071 | 10 | 1.49397 | asphere |
| 4 | 163.86 | 48 | air |  |
| 5 | 141.441 | 22 | 1.49397 |  |
| 6 | -152.328 | 82 | air | asphere |
| 7 | -49.821 | 6 | 1.49397 | asphere |
| 8 | -1000 | 5 | air |  |
| 9 | infinity | 10 | 1.51953 | face plate of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.857408E-08 | -3.088194E-12 | 1.494529E-15 | -3.949006E-19 |
| 3 | 0 | -8.396169E-08 | -8.889261E-12 | -1.569215E-15 | -1.548692E-19 |
| 6 | -3.5 | -1.526258E-08 | -3.35477E-11 | 1.358833E-14 | -2.310083E-18 |
| 7 | -1 | -6.069569E-07 | 3.456111E-10 | -1.650687E-13 | 2.463624E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 133.18 | mm | 0.533 | printed | table |
| bf | distance from surface 9 to the image | paraxial | 10 | mm | 0.1 | printed | d9, the thickness of the face plate |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text only says that the second lens lies at or near the entrance pupil, seen from the
  screen. So its front, surface 3, is the best guess.
- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- Radius 6: the patent prints 152.328 without the sign. With -152.328 the printed focal length
  follows from the table.
- The patent prints the magnification as 9.2, from the tube to the screen. Here the light comes from
  the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
