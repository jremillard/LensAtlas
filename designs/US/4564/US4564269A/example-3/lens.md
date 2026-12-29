# Wide projection television lens with a cooled tube, 103.5 mm F/1.12

- lens: US4564269A/example-3
- source: US4564269A
- example: Example 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 103.5
- f_number: 1.12
- half_field_deg: 28.4
- magnification: -0.125755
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

- Object at a distance of 933.332 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.591 | 11 | 1.49380 | asphere |
| 2 | -383.684 | 90 | air |  |
| 3 | 97.238 | 22 | 1.62286 |  |
| 4 | -114.795 | 3 | air |  |
| 5 | -88.542 | 5 | 1.59048 |  |
| 6 | -130.879 | 57.5 | air | asphere |
| 7 | -49.159 | 5 | 1.49380 | asphere |
| 8 | infinity | 5 | 1.45000 | cooling liquid |
| 9 | infinity | 8 | 1.51872 | face plate of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.5691E-07 | -4.0068E-11 | 2.1016E-14 | -3.7685E-18 |
| 6 | 0 | 9.5381E-08 | -7.3871E-11 | 1.228E-14 | -3.3177E-18 |
| 7 | -1 | -2.2891E-06 | 1.2283E-10 | 8.423E-14 | -2.0592E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.5 | mm | 0.414 | printed | table |
| image | distance from the last surface to the image | paraxial | 8 | mm | 0.15 | printed | d9, the thickness of the face plate |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- The patent prints the magnification as -7.952, from the tube to the screen. Here the light comes
  from the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
