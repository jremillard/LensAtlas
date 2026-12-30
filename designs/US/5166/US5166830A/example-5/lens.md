# Two-lens aspheric bar code reader lens, 17.5 mm, f/6.5

- lens: US5166830A/example-5
- source: US5166830A
- example: Example 5, in text.md
- type: scanner lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for hand-held bar code readers. Two equal aspheric meniscus lenses stand back to back
around the stop, so only one kind of lens has to be made. It images the bar code onto a line sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line as is usual; the patent does not name the wavelength.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 41.41 from surface 1.
- Stop: surface 3.
- F-number 6.5 (printed, for an object at infinity).
- Field: image heights up to 7.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.709 | 2.8 | 1.7254 |  |
| 2 | 10.3507 | 0.7 | air | asphere |
| 3 | infinity | 0.7 | air | stop |
| 4 | -10.3507 | 2.8 | 1.7254 | asphere |
| 5 | -7.709 | 25.462 | air |  |
| 6 | infinity | 0.8 | 1.505 | cover glass |
| 7 | infinity | 0 | air | cover glass |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.5552 | 6.7265E-05 | -1.1463E-05 | -2.6116E-06 | -1.0033E-07 |
| 4 | 2.5552 | -6.7265E-05 | 1.1463E-05 | 2.6116E-06 | 1.0033E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5 | mm | 0.07 | printed |  |
| f1 | focal length | of the first lens | 28.8 | mm | 0.1152 | printed |  |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated, not printed: it gives the printed reading width of 23 mm on the
  sensor width of 15 mm. The space behind the last lens is calculated for it.
- The patent prints thickness and index of the cover glass but not its place. It is put directly in
  front of the sensor; its place does not change the image.
- The patent gives surfaces 4 and 5 as mirror images of surfaces 2 and 1.
- The first surface has no aspheric terms, as the text allows. The conic constant is printed under
  the name K1, but it stands in front of the terms of surface 2 and K1 is not listed again for
  surface 5, so it is taken for surface 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
