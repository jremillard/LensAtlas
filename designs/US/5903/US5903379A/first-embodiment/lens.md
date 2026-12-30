# Laser scanning lens with tilted glass plates, 2 elements, 200 mm

- lens: US5903379A/first-embodiment
- source: US5903379A
- example: First embodiment, tables 1 to 3, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: toroid or cylinder, tilted
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 30.9
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax). The turning mirror runs in a
closed housing, and the light leaves through a glass plate that is tilted by 3 degrees so that its
reflections do no harm. The tilted plate bends the scan line a little; a second plate near the
end, tilted by 20 degrees, makes it straight again. The plastic lens and the glass lens between
them focus the beam and image the mirror facet onto the drum. The table runs from the turning
mirror to the drum.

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
  usual conic constant (0 is a sphere). The terms of the aspheric table are for the YZ plane, with
  r = y. The field is along y.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
  The curves of surfaces 5 and 6 are turned about a line parallel to y. The curve of surface 8 is
  turned the other way: the arc across the scan line, radius -17.5, is turned about a line
  parallel to x with the radius -118.57. The patent says this only for the lens before; a sister
  patent, US5861978A, says it for this shape of lens, and only then the focus is right.

## System

- Object at infinity.
- Stop: 17 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 30.9 degrees.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 2 | 1.51072 | cover plate |
| 3 | sphere | infinity | 0 | air |  |
| 4 | coordinate break |  | 28 |  |  |
| 5 | toroid | y: 2000, x: -343.5 | 5 | 1.48617 | element 1 |
| 6 | toroid | y: -1000, x: 500 | 2.5 | air |  |
| 7 | toroid | y: infinity, x: -56.89 | 12 | 1.51072 | element 2 |
| 8 | toroid | y: -118.57, x: -17.5 | 50 | air |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 2 | 1.51072 | compensation plate |
| 11 | sphere | infinity | 0 | air |  |
| 12 | coordinate break |  | 147 |  |  |
| 13 | sphere | infinity |  |  | image, the drum |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 10 | -4.73E-06 | -4.1E-10 | 5.19E-13 |
| 6 | 25 | -3.99E-06 | -2.5E-10 | 2.41E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 3 | 0 | decenter first |
| 4 | 0 | 0 | 0 | -3 | 0 | tilts first |
| 9 | 0 | 0 | 0 | 20 | 0 | decenter first |
| 12 | 0 | 0 | 0 | -20 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line (y) | 200 | mm | 0.8 | printed | table 1 |
| h | height of the chief ray on the drum along the scan line | beam at 30.9 deg | 108 | mm | 0.6 | printed | table 1, half of the scanning line of 216 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: the beam lands at 34.9, 69.8 and 107.9 mm for 10, 20 and 30.9 degrees
  (half of the printed scan line: 108 mm). The focus stays within 0.4 mm of the drum along the
  scan line and within 7 mm across it, with the light starting as a line on the turning mirror.
  The scan line is straight within 0.003 mm.
- The stop is the turning mirror (polygon). The light goes straight on here, without the fold.
- The cylinder lens in front of the turning mirror is printed too: radius 30.0 across the scan
  line and flat, thickness 4.0, index 1.51072, 57.04 mm in front of the mirror.
- The second embodiment has the same lens and other places of the plates; its laser comes from the
  front, above the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
