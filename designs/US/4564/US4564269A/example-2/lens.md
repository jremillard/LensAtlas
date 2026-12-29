# Wide projection television lens with a cooled tube, 103.9 mm F/1.11

- lens: US4564269A/example-2
- source: US4564269A
- example: Example 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 103.9
- f_number: 1.11
- half_field_deg: 27.1
- magnification: -0.126072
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

- Object at a distance of 940.1061 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.029 | 11 | 1.49380 | asphere |
| 2 | -491.036 | 90 | air |  |
| 3 | 93.718 | 24 | 1.62286 |  |
| 4 | -110.115 | 3 | air |  |
| 5 | -87.097 | 5 | 1.59501 |  |
| 6 | -144.756 | 56 | air | asphere |
| 7 | -48.366 | 5 | 1.49380 | asphere |
| 8 | infinity | 5 | 1.45000 | cooling liquid |
| 9 | infinity | 8 | 1.51872 | face plate of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.4167E-07 | -2.2352E-11 | 9.7419E-15 | -1.9587E-18 |
| 6 | 0 | 1.6171E-07 | -1.7475E-10 | 5.9843E-14 | -1.3108E-17 |
| 7 | -1 | -2.28E-06 | 1.9485E-10 | -6.5121E-14 | 1.2473E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.9 | mm | 0.416 | printed | table |
| image | distance from the last surface to the image | paraxial | 8 | mm | 0.15 | printed | d9, the thickness of the face plate |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- The patent prints the magnification as -7.932, from the tube to the screen. Here the light comes
  from the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
