# Laser scanning lens, 2 elements, 100 mm, half field 48 degrees

- lens: US5774250A/table-2
- source: US5774250A
- example: Table 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 48
- wavelength_um: 0.78
- reading: AI

## Description

A short f-theta lens with a very wide scan for a laser printer, by Fuji Photo Optical. An aspheric
plastic lens of low power, then a plano-convex glass lens. The patent describes the lens along the
scan line only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- y runs along the scan line.
- Refractive index: the text does not name the wavelength.

## System

- Object at infinity.
- Stop: 18.112 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 48 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um. It is an assumption, the usual laser.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -62.593 | 6.673 | 1.52540 |  |
| 2 | even asphere | -58.616 | 2.383 | air |  |
| 3 | sphere | infinity | 10.486 | 1.80518 |  |
| 4 | sphere | -90.362 | 102.886 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.471E-05 | 5.504E-08 | -6.483E-11 | 2.489E-14 |
| 2 | 0 | -7.565E-06 | 1.583E-08 | -3.708E-12 | -4.175E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 1.5 | printed | Table 2, in text.md |
| h | height y of the light point on the drum | field 48 deg | 83.78 | mm | 1.3 | printed | focal length 100 mm times the angle (f-theta lens), in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Check over the scan of 0 to 48 degrees: along the scan line the focus is 0.4 to 1.0 mm in front of
  the drum. The beam lands 83.50 mm from the middle at the end of the line.
- The power across the scan line is not printed: the second lens may be a toric or a cylinder lens
  there. The table is the lens along the scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.
