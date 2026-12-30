# Laser scanning lens with diffractive grooves, 3 elements, 300 mm line

- lens: US6201626B1/embodiment-2
- source: US6201626B1
- example: Second embodiment, tables 4 to 6
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, diffractive, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 43
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer with several beams, by Asahi Kogaku (Pentax). The lasers differ
a little in color, and an ordinary lens would write lines of different length. Fine grooves on one
face cancel this. A long narrow third lens works almost only across the scan line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve along the scan line is
  turned about an axis parallel to the scan line.
- Diffractive surface: the table C2 C4 … gives the added path difference in mm, C2 r² + C4 r⁴ + …,
  at the design wavelength in the first order. A negative C2 brings light together.

## System

- Object at infinity.
- Stop: 50 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -111.618 | 7 | 1.48617 | element 1, diffractive, asphere |
| 2 | sphere | -97.974 | 2 | air | asphere |
| 3 | sphere | infinity | 15 | 1.76591 | element 2 |
| 4 | sphere | -191.651 | 110 | air |  |
| 5 | toroid | y: -668.742, x: 32.34 | 5 | 1.48617 | element 3, asphere |
| 6 | sphere | -672.495 | 88.12 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 2.8 | -1.304E-06 | 3.39E-10 | 1.732E-14 |
| 2 | 0.8 | -9.94E-07 | 1.126E-10 | 3.208E-14 |
| 5 | 0 | 7.934E-09 | 4.05E-13 | -2.534E-17 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -1.3979160E-04 | -3.8173200E-08 | 1.2331800E-11 | -1.0093200E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.4 | printed | first line of the table |
| h | height of the chief ray on the paper along the scan line | mirror 50 mm in front of surface 1, beam at 43 deg | 150 | mm | 0.6 | printed | scan width of 300 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table starts with a cylinder lens in front of the turning mirror, left out here because the
  mirror turns only the light behind it: index 1.51072, 4 mm thick, radius of 50 mm across the scan
  line and flat along it, then flat; 94.5 mm from it to the mirror. It makes a line of light on the
  mirror, so that a tilted facet does no harm.
- Surfaces 1 to 6 are #4 to #9 of the patent.
- The patent prints the path difference in wavelengths; C is that number times 0.00078 mm.
- Table 6 repeats the P2 of the first embodiment, -0.1712. The printed focal length of the grooves
  alone, 3576.9 mm, needs -0.17922; with it the whole lens has a focal length of 199.99 mm, with the
  printed number 200.45. So -0.17922 is used.
- With the printed terms the focus along the scan line moves away by 5 mm at the ends of the line,
  although the height fits the rule within 0.1 %. One term may be misprinted; no single one can be
  proven.
- Table 5 gives the last line of aspheric terms for #6, a flat surface according to the text. They
  belong to #8, as in table 2: with them the light stays sharp across the whole line.
- Check over the scan up to 43 degrees: along the scan line the focus lies between -5.5 and +0.2 mm
  from the paper, across it between -1.3 and +0.2 mm. The spot is at 149.94 mm at the end.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
