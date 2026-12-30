# Single plastic f-theta scan lens with radii that change along the line, for a converging beam

- lens: US6081386A/lens-20
- source: US6081386A
- example: Lens 20, last preferred embodiment, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, toroid, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

A scan lens by Ricoh for a laser printer, made of a single thick plastic lens. The beam already
comes together a little when it meets the turning mirror. Along the scan line both faces are
aspheres. Across it they are circles whose radius changes from the middle to the ends. The patent is
about small uneven spots of the refractive index inside molded plastic lenses and how to live with
them.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the 780 nm of the laser.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Across the scan line the faces are circles whose radius changes with y: r(y) = r + D1 y + D2 y² +
  D3 y³ + …, with r the printed radius at y = 0.

## System

- Object at a distance of -260.54 from surface 1.
- Stop: 48.06 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it.
- Field: image heights up to 105.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 199.5, x: -40.03 | 20 | 1.51933 | asphere |
| 2 | toroid | y: -216, x: -15.76 | 106.64 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -35.1384 | -1.985E-07 | 2.169E-11 | 1.902E-15 | -1.88E-19 |
| 2 | 2.106 | -3.709E-07 | 1.713E-11 | -5.93E-15 | 1.48E-18 |

Radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D8 | D10 | D12 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -0.0119 | 0 | 1.678E-05 | 0 | -1.7646E-08 | 9.9902E-12 | -2.8355E-15 | 3.154E-19 |
| 2 | -4.0244E-04 | -0.0010448 | 1.6834E-06 | 7.8853E-07 | -4.0206E-10 | -1.0976E-10 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | along the scan line | 106.64 | mm | 1 | printed | table of the distances D |
| across_im | image distance across the scan line | line focus on the turning mirror | 106.64 | mm | 2.5 | printed | table of the distances D |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: without the lens the beam would come together 308.6 mm behind the turning mirror
  (printed), so 260.54 mm behind surface 1. This is a virtual object, and its distance is negative.
  As the mirror turns, this point moves on a circle around it.
- The stop is the turning mirror, 48.06 mm in front of the lens.
- Check: rays were traced in space. At 15, 30 and 42 degrees the spot lands at 36.11, 72.52 and
  101.69 mm: the scan is even within 0.6 %. The rays meet within 0.03 mm along the line and 0.06 mm
  across it over the whole scan. So all terms are right.
- Field: half of the printed scan width of 210 mm.
- The other examples of the patent give the radii across the scan line only for the middle of the
  lens and were not taken.
- A part of the table for the uneven refractive index inside the lens is left out here: the numbers
  belong to molded samples, not to the design.
- The table was read by an AI from the text of the patent and traced before it was taken.
