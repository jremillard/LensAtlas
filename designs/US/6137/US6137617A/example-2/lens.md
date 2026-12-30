# Laser scanning lens of one element, 136 mm, 220 mm line

- lens: US6137617A/example-2
- source: US6137617A
- example: Second Example, table 2 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid, sphere
- materials: refractive index
- configurations: 1
- object: finite
- half_field_deg: 46.342
- wavelength_um: 0.788
- reading: AI

## Description

A single plastic lens for a laser printer, by Matsushita. It focuses the beam from a turning polygon
mirror and makes the light point run at an even speed along a line of 220 mm. The laser comes in
from the side, so the point where the mirror throws it back wanders during the turn. The patent
moves the mirror a little and gives the lens a back face with unequal halves to make up for it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D1 y + D2 y² + D3 y³ + …). The
  radius cell has Rs, the value on the axis. The odd terms are the patent's BOC, BOD and BOE, the
  even ones BC to BF.
- Refractive index is at 788 nm, the wavelength of the laser.

## System

- Object at a distance of -361.7 from surface 1.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 2 mm
  for drawings.
- Half field: 46.342 degrees.
- Wavelengths: 0.788 um. The main one is 0.788 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.31 | air | stop, turning mirror (polygon) |
| 2 | toroid | y: 57.19, x: infinity | 11 | 1.51933 | asphere |
| 3 | toroid | y: 116.13, x: -14.98 | 113.69 | air | asphere |
| 4 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -9.61152E-06 | 5.15635E-09 | -1.52966E-12 | 2.0511E-16 |
| 3 | 0 | -6.3983E-06 | 2.1912E-09 | -3.7754E-13 | 9.9754E-17 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D8 |
|---|---|---|---|---|---|---|---|
| 3 | -9.1215E-04 | 6.504E-04 | 2.6466E-07 | -6.8376E-07 | -6.7168E-11 | 3.0957E-10 | -2.828E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | beam at 46.342 deg | 110 | mm | 0.8 | printed | half of the scanning width Y_0 in table 2, text.md |
| h_half | height y of the light point on the drum | beam at 23.171 deg | 55 | mm | 0.6 | printed | even speed: fm times the angle, fm = 136 in table 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon). The light goes straight on here, without the fold,
  and the scan angle is the field angle. In truth the laser comes in at 60 degrees to the axis (from
  the side of positive y), the mirror face lies 7 mm from the center of the polygon, and at the
  middle of the scan the beam meets it 2.11 mm from the middle of the face, on the side away from
  the laser.
- The patent says that the beam can run together or apart on its way, but does not print how much.
  Without the lens it comes together 362 mm behind the turning mirror; this makes the middle of the
  line sharp. This is a virtual object, and its distance is negative.
- Across the scan line a cylinder lens in front of the mirror, not described in numbers, focuses the
  beam on the mirror face.
- Check with the turning polygon traced as described above, over the whole scan: the light point
  lands within 0.24 mm of its place, the focus along the line stays within -0.6 and 0.0 mm of the
  drum, and across it within -6.3 and 0.9 mm. That proves the table along the line.
- Four numbers of table 2 are misprinted and corrected here: AE2 is 2.19120 x 10^-9 (printed
  10^-10), BC 6.50400 x 10^-4 (0.65040), BOC negative and BOE -6.71680 x 10^-11 (10^-10). The
  examples 3 to 5 have nearly the same numbers and show them right. With the printed ones the light
  misses the drum by up to 54 mm.
- Across the line the focus runs 6 mm away from the drum at both ends; in examples 3 to 5 it stays
  within 1.1 mm. One more digit of the terms D2 to D8 is probably misprinted. Several single changes
  repair it almost as well, for example BD -6.73760 or BF -2.52800, so the numbers are as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
