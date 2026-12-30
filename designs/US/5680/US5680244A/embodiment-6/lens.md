# Laser scanning lens, 2 elements, 302 mm line

- lens: US5680244A/embodiment-6
- source: US5680244A
- example: Sixth embodiment, table 6
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 23
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for a laser printer, by Minolta. The beam already runs together when it meets the
mirror, so the lens has almost no power of its own or even a negative one, and the printer can be
shorter. The lens keeps the line sharp and the spot moving at even speed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -36.905 from surface 1.
- Stop: 30 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.678 | 8 | 1.51118 | element 1 |
| 2 | -95.084 | 18.69 | air |  |
| 3 | 31.304 | 8 | 1.48457 | element 2, asphere |
| 4 | 30.295 | 169.1471 | air | asphere |

Materials are given by their refractive index.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | -4.93579 | -3.362E-03 | -7.627E-06 | -9.441E-10 | 1.288E-13 | 4.025E-17 |
| 4 | -5.4566 | -2.208E-03 | -6.858E-06 | 3.508E-10 | 4.27E-13 | -3.714E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -41.824 | mm | 0.167296 | printed | table 6 |
| bf | distance from the last surface to the image |  | 169.1471 | mm | 0.8 | printed | table 6 |
| h | height of the chief ray on the drum | mirror 30 mm in front of surface 1, beam at 23 deg | 150.83 | mm | 0.90498 | printed | k times the angle, table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light that falls on the mirror is not parallel: it would come together 66.905 mm behind the
  mirror. So the object distance is -36.905 mm, on the image side of surface 1.
- Table 6 prints three aspheric terms with the wrong sign: A2 and A4 of surface 4 (2.208E-3 and
  6.858E-6; negative here) and A10 of surface 3 (-4.025E-17; positive here). With the corrected A2
  the focal length is -41.82 mm and the image lies at 169.147 mm, as printed. With all three the
  beam stays sharp over the whole scan and its height follows the angle; as printed no light gets
  through at the edge. The last distance is printed as -169.1471; the printed total length of 225.71
  mm needs the plus sign.
- Check over the scan up to 23 degrees: along the scan line the focus stays within 1.3 mm of the
  drum. The height at 23 degrees is 150.83 mm; the patent gives 143.778. The printed height does not
  agree with the printed k = 375.726, which gives 150.83 at 23 degrees; the calculated height does.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
