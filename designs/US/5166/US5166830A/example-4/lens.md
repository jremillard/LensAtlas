# Two-lens aspheric bar code reader lens, 21.15 mm, f/10.3

- lens: US5166830A/example-4
- source: US5166830A
- example: Example 4, in text.md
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

- Object at a distance of 63.34 from surface 1.
- Stop: surface 3.
- F-number 10.3 (printed, for an object at infinity).
- Field: image heights up to 14.35.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.5094 | 3.75 | 1.4892 | asphere |
| 2 | 4.8377 | 1.4571 | air | asphere |
| 3 | infinity | 1.4571 | air | stop |
| 4 | -4.8377 | 3.75 | 1.4892 | asphere |
| 5 | -4.5094 | 23.448 | air | asphere |
| 6 | infinity | 0.7 | 1.514 | cover glass |
| 7 | infinity | 0 | air | cover glass |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.2906 | -1.5274E-04 | 2.3856E-06 | -4.1937E-07 | -5.7617E-08 |
| 2 | 3.4085 | -9.1084E-04 | -3.5453E-04 | 8.6884E-17 | 3.4131E-20 |
| 4 | 3.4085 | 9.1084E-04 | 3.5453E-04 | -8.6884E-17 | -3.4131E-20 |
| 5 | 0.2906 | 1.5274E-04 | -2.3856E-06 | 4.1937E-07 | 5.7617E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.15 | mm | 0.0846 | printed |  |
| f1 | focal length | of the first lens | 28.58 | mm | 0.11432 | printed |  |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated, not printed: it gives the printed reading width of 66 mm on the
  sensor width of 28.7 mm. The space behind the last lens is calculated for it. The patent also
  shows curves for a reading width of 86 mm.
- The patent prints thickness and index of the cover glass but not its place. It is put directly in
  front of the sensor; its place does not change the image.
- The patent gives surfaces 4 and 5 as mirror images of surfaces 2 and 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
