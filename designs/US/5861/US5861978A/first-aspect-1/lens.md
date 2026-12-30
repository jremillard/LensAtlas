# Laser scanning lens for a beam from below, 2 elements, 135.6 mm

- lens: US5861978A/first-aspect-1
- source: US5861978A
- example: First embodiment of first aspect, table 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.6
- half_field_deg: 45.67
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax). The laser light comes up to the
turning mirror from below, at 8 degrees, so that stray reflections of the dust cover pass beside the
lenses. The two lenses are shifted across the scan line to keep it straight. The first lens is
plastic, the second glass. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius. K is the
  usual conic constant (0 is a sphere). For a toroid r = y.
- The field is along y, the direction of the scan line.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
  The curves of the first element are turned about a line parallel to y. The last surface is
  turned the other way: the arc across the scan line is turned about a line parallel to x.

## System

- Object at infinity.
- Stop: 20 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.67 degrees.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2 | 1.51072 | glass plate of the housing |
| 2 | sphere | infinity | 8.2 | air |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | toroid | y: 127.21, x: 395 | 5 | 1.48617 | element 1 |
| 5 | toroid | y: 1076.5, x: 11 | 4 | air |  |
| 6 | toroid | y: infinity, x: 71.876 | 15 | 1.51072 | element 2 |
| 7 | toroid | y: -120, x: -13.4 | 0 | air |  |
| 8 | coordinate break |  | 127.437 |  |  |
| 9 | sphere | infinity |  |  | image, the drum |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 9.64 | -4.81E-06 | 3.63E-09 | -1.627E-12 |
| 5 | 26.33 | -2.396E-06 | 2.026E-09 | -6.37E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | -3.5 | 0 | 0 | 0 | 0 | decenter first |
| 8 | 3.5 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line (y) | 135.6 | mm | 0.5424 | printed | table 1 |
| h | height of the chief ray on the drum along the scan line | beam at 45.67 deg | 108 | mm | 1 | printed | table 1, half of the scanning width of 216 mm |
| dx | height of the chief ray on the drum across the scan line | beam at 0 deg | -9.05 | mm | 0.2 | printed | table 1, deviation at objective surface |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass plate of the housing (thickness 2.0, 20.0 mm from the turning mirror) is part of the
  table here. The patent prints it above the table. Its index is not printed; it is taken as that of
  the other glass, 1.51072. Without the plate the beam at 45.67 degrees meets the first lens 1 mm
  farther out, and its focus moves by 25 to 40 mm.
- Check with real rays: the beam lands at 35.6, 71.5, 108.7 mm for 15, 30 and 45.67 degrees. Its
  focus stays within 8 mm of the drum along the scan line, 6 mm in front of it at 45.67 degrees. The
  ends react strongly to the last digits of the terms.
- The stop is the turning mirror (polygon). The light goes straight on here, without the fold.
- In the patent the light meets the turning mirror 8 degrees out of the plane of the scan, so that
  reflections of the plate miss the drum. The beams of one scan then lie on a flat cone. Here they
  lie in the plane y, z. Traced with the cone, the scan line is straight within 0.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
