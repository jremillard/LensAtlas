# Wide projection television lens with a cooled tube, 101.2 mm F/1.1

- lens: US4564269A/example-1
- source: US4564269A
- example: Example 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 101.2
- f_number: 1.1
- half_field_deg: 28.56
- magnification: -0.125047
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on a big screen, by Nippon Kogaku (Nikon). It
has three plastic lenses and one of glass, which does most of the work. The glass lens and the shape
of the others keep the picture sharp when the room gets warmer. A layer of liquid or silicone joins
the last lens and the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 546.1 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. K here is smaller by 1.

## System

- Object at a distance of 943.268 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.454 | 11 | 1.49380 | asphere |
| 2 | -1542.254 | 68 | air |  |
| 3 | 116.976 | 20 | 1.62286 |  |
| 4 | -110.914 | 2.87 | air |  |
| 5 | -89.375 | 5 | 1.59501 |  |
| 6 | -127.071 | 58.8 | air | asphere |
| 7 | -48.609 | 5 | 1.49380 | asphere |
| 8 | infinity | 5 | 1.45000 | cooling liquid |
| 9 | infinity | 8 | 1.51872 | face plate of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.5396E-07 | 2.2757E-13 | -2.1205E-15 | -9.044E-19 |
| 6 | 0 | -1.5389E-09 | -2.5521E-11 | 9.2353E-15 | -6.0222E-18 |
| 7 | -1 | -1.695E-06 | -4.0698E-10 | 3.1136E-13 | -4.64E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 101.2 | mm | 0.405 | printed | table |
| image | distance from the last surface to the image | paraxial | 8 | mm | 0.15 | printed | d9, the thickness of the face plate |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- Radius 4: the patent prints 110.914 without the sign. With -110.914 the printed focal length
  follows from the table.
- The patent prints the magnification as -7.997, from the tube to the screen. Here the light comes
  from the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
