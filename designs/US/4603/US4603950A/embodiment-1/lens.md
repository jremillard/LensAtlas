# Projection television lens, 134.115 mm F/1.18

- lens: US4603950A/embodiment-1
- source: US4603950A
- example: First embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 134.115
- f_number: 1.18
- half_field_deg: 22.7
- magnification: -0.108814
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

- Object at a distance of 1432.7392 from surface 1.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.166 | 10 | 1.49397 | asphere |
| 2 | 782.238 | 52 | air |  |
| 3 | 118.384 | 10 | 1.49397 | asphere |
| 4 | 165.936 | 40 | air |  |
| 5 | 148.675 | 22 | 1.49397 |  |
| 6 | -151.726 | 86 | air | asphere |
| 7 | -49.814 | 6 | 1.49397 | asphere |
| 8 | -1000 | 5 | air |  |
| 9 | infinity | 10 | 1.51953 | face plate of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.338372E-08 | -4.898615E-12 | 1.589234E-15 | -3.713102E-19 |
| 3 | 0 | -9.699471E-08 | 5.23779E-12 | -7.595132E-15 | 6.318694E-19 |
| 6 | -3.5 | -3.986701E-08 | -1.130604E-11 | 2.190766E-15 | -3.620652E-19 |
| 7 | -1 | -1.974215E-07 | -8.182484E-11 | 9.704079E-16 | 1.116255E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.115 | mm | 0.536 | printed | table |
| bf | distance from surface 9 to the image | paraxial | 10 | mm | 0.1 | printed | d9, the thickness of the face plate |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text only says that the second lens lies at or near the entrance pupil, seen from the
  screen. So its front, surface 3, is the best guess.
- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- The patent prints the magnification as 9.19, from the tube to the screen. Here the light comes
  from the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
