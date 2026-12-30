# Two-lens aspheric bar code reader lens, 18 mm, f/6.5

- lens: US5166830A/example-1
- source: US5166830A
- example: Example 1, in text.md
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

- Object at a distance of 42.19 from surface 1.
- Stop: surface 3.
- F-number 6.5 (printed, for an object at infinity).
- Field: image heights up to 7.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0771 | 3 | 1.7254 | asphere |
| 2 | 5.2044 | 0.6 | air | asphere |
| 3 | infinity | 0.6 | air | stop |
| 4 | -5.2044 | 3 | 1.7254 | asphere |
| 5 | -5.0771 | 25.798 | air | asphere |
| 6 | infinity | 0.8 | 1.505 | cover glass |
| 7 | infinity | 0 | air | cover glass |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.4052 | 2.5966E-04 | 2.7546E-05 | -1.2619E-06 | 4.2774E-07 |
| 2 | 3.2397 | -1.4917E-04 | -5.7793E-05 | 1.6407E-05 | -9.1923E-06 |
| 4 | 3.2397 | 1.4917E-04 | 5.7793E-05 | -1.6407E-05 | 9.1923E-06 |
| 5 | 0.4052 | -2.5966E-04 | -2.7546E-05 | 1.2619E-06 | -4.2774E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed |  |
| f1 | focal length | of the first lens | 26.23 | mm | 0.10492 | printed |  |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated, not printed: it gives the printed reading width of 23 mm on the
  sensor width of 15 mm. The space behind the last lens is calculated for it. The patent also shows
  curves for a reading width of 43 mm.
- The patent prints thickness and index of the cover glass but not its place. It is put directly in
  front of the sensor; its place does not change the image.
- The patent gives surfaces 4 and 5 as mirror images of surfaces 2 and 1.
- Corrected misprint: E1 is printed as -2.5966 x 10^-4. With the plus sign the light on the axis
  meets within 0.002 waves instead of 0.7, and the spots stay below 0.02 mm out to the edge of the
  sensor instead of 0.3 mm. No other change of one digit, sign or power of ten does this.
- The table was read by an AI from the text of the patent and traced before it was taken.
