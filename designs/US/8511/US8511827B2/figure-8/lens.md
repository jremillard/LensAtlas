# Projection lens for a head-worn display, telecentric, 21.1 mm

- lens: US8511827B2/figure-8
- source: US8511827B2
- example: Table 3, FIG. 8 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.1
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: AI

## Description

Lens that projects the picture of a small mirror display in a projector worn on the head. By The
Arizona Board of Regents on behalf of the University of Arizona, from the patent "Head-mounted
projection display using reflective microdisplays". It is telecentric toward the display, so the
light falls straight on it, and leaves 30 mm for a beam splitter. An early step of the design with
five glass lenses; the final lens (figure 10) has the same task with plastic lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use an entrance pupil of 8 mm
  for drawings.
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.9831514 | 7.199 | 1.772499 / 49.6 | element 1 |
| 2 | 18.31108732 | 18.74851 | air |  |
| 3 | 37.26417226 | 4.646097 | 1.772499 / 49.6 | element 2 |
| 4 | -51.05918244 | 9.065786 | air |  |
| 5 | infinity | 11.41511 | air | stop |
| 6 | -14.31228599 | 4.642326 | 1.84666 / 23.8 | element 3 |
| 7 | 121.7152043 | 6.393417 | 1.6779 / 55.3 | cemented, element 4 |
| 8 | -20.60785676 | 0.1 | air |  |
| 9 | 60.8179454 | 5.789755 | 1.772499 / 49.6 | element 5, asphere |
| 10 | -38.94828517 | 29.99994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -8.95E-06 | 6.83E-09 | -1.56E-11 | 2.28E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 21.1 | mm | 0.07 | printed | Table 3, FIG. 8 in text.md |
| bf | back focus | object at infinity | 30 | mm | 0.01 | printed | Table 3, FIG. 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost all minus signs of the radii; the same is true for all six patents
  of this family. All 512 choices of signs were tried. With one of them f = 21.036 (printed 21.1),
  and the image falls on the printed 29.99994 to 0.0001 mm; the next best choice misses by 3 mm.
- With these signs beams of 7.6 mm at 0, 10, 20 and 27.5 degrees meet within 0.007 mm (rms), which
  confirms them.
- The glasses are printed as code numbers: 772499.496 is n = 1.772499, v = 49.6; 846660.238 is
  1.84666 / 23.8; 677900.553 is 1.6779 / 55.3.
- The text says F/2.5 for the lens from which this one was developed, and gives no F-number for this
  one.
- The table was read by an AI from the text of the patent and traced before it was taken.
