# Projector lens for a reflecting display, f 28 mm, long back distance

- lens: US6193376B1/tables-1-and-3
- source: US6193376B1
- example: Tables 1 and 3, first and third embodiments, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta for projectors with a reflecting display. The lens lets the light
arrive at right angles at every point of the display and leaves 80 mm of space for the parts that
bring in the light of the lamp. The first embodiment uses it with a liquid crystal display, the
third one with a mirror display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: image heights up to 20.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.96419 | 10 | 1.493 / 58.34 |  |
| 2 | 35.0897 | 7.487588 | air | asphere |
| 3 | 116.64822 | 3.8 | 1.7545 / 51.57 |  |
| 4 | 35.94527 | 7.22079 | air |  |
| 5 | 145.22633 | 10 | 1.7985 / 22.6 |  |
| 6 | 183.34358 | 50.42772 | air |  |
| 7 | -1150.6159 | 7.976524 | 1.636072 / 31.04 |  |
| 8 | -61.60857 | 27.350425 | air |  |
| 9 | infinity | 29.006144 | air | aperture stop |
| 10 | -2064.89337 | 12.505885 | 1.509427 / 67.44 |  |
| 11 | -29.69479 | 3.893375 | 1.847209 / 25.53 |  |
| 12 | -85.56005 | 23.514512 | air |  |
| 13 | -150.33264 | 11.260397 | 1.50574 / 64.67 |  |
| 14 | -52.79312 | 0.1 | air |  |
| 15 | -188.19976 | 10.583298 | 1.493 / 58.34 | asphere |
| 16 | -51.15607 | 80.000179 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.99686E-06 | 2.76652E-10 | -2.6734E-12 |
| 15 | 0 | -2.07988E-06 | 2.60358E-11 | -1.30976E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table | object at the printed distance | 80.000179 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text lost minus signs. r7 is printed as 1150.61590 and r11 as 2064.89337. With -1150.61590 and
  -2064.89337 the image lies at 80.00018 mm, as printed (80.000179); with the printed signs it lies
  at 71.0 mm. No other change of up to three signs does this.
- Tables 1 and 3 give the same lens but other signs of the aspheric terms. Table 1 prints for r2 -,
  +, + and for r16 +, +, +; Table 3 prints -, -, - and -, +, -. Used: -, +, - and -, +, -. Of all 64
  sets of signs only this one keeps points up to 20 mm from the middle sharp within 0.02 mm and
  agrees with one of the two tables at every term.
- The table was read by an AI from the text of the patent and traced before it was taken.
