# Infrared panorama camera with a convex and a flat mirror, 3 to 5 µm, 360 degrees around, F/2

- lens: US5710661A/table-5
- source: US5710661A
- example: Table 5, in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.0
- wavelength_um: 4.0
- reading: AI

## Description

A camera for heat radiation that sees the whole horizon at once. A convex mirror and a flat ring
mirror turn the picture inside out, so that the horizon lies at the rim of the ring, where the
picture is sharpest. Seven lenses image it on a cooled detector.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 4 µm, from published data, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: 12.7 mm diameter at the stop.
- Field: image heights up to 4.83.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 25.48636 | -57.23128 | mirror |  |
| 2 | sphere | infinity | 149.06752 | mirror |  |
| 3 | sphere | 159.96158 | 12.7 | 2.4332 | zinc selenide |
| 4 | even asphere | -62.35446 | 6.60146 | air |  |
| 5 | sphere | -79.67472 | 2.54 | 1.4097 | calcium fluoride |
| 6 | sphere | 47.0662 | 102.62362 | air |  |
| 7 | sphere | 130.09118 | 12.7 | 2.4332 | zinc selenide |
| 8 | even asphere | -79.375 | 18.61566 | air |  |
| 9 | sphere | -32.13862 | 2.54 | 1.4097 | calcium fluoride |
| 10 | sphere | 38.90772 | 2.27838 | air |  |
| 11 | sphere | -124.99848 | 2.54 | 2.252 | zinc sulfide |
| 12 | even asphere | 73.69302 | 50.44694 | air |  |
| 13 | sphere | 34.23412 | 5.08 | 2.4332 | zinc selenide |
| 14 | even asphere | -111.42218 | 1.23444 | air |  |
| 15 | sphere | -76.55814 | 2.54 | 2.252 | zinc sulfide |
| 16 | even asphere | -1149.6421 | 5.59816 | air |  |
| 17 | sphere | infinity | 25.4 | air | stop, cold iris |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.6846 | 1.098427E-07 | -6.507585E-12 | 3.577287E-16 | -2.195198E-20 |
| 4 | 0 | 2.410438E-06 | -1.551227E-09 | 1.554067E-12 | -6.317443E-16 |
| 8 | 0 | 3.698039E-06 | -4.152369E-09 | 4.04644E-12 | -1.756613E-15 |
| 12 | 0 | -1.411479E-05 | 1.010757E-07 | -6.708733E-10 | 2.111344E-12 |
| 14 | 0 | 9.824823E-07 | -1.01681E-08 | -9.98415E-12 | 2.237693E-13 |
| 16 | 0 | 6.102374E-06 | 4.596928E-09 | 1.913262E-10 | -1.462943E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 25.4 | mm | 0.06 | printed | 1 inch |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is in inches and starts at the detector. Here it is turned around, light enters from the
  scene, and all lengths are in mm (1 inch = 25.4 mm). Dummy planes in air are joined.
- The patent prints no index. Published values at 4 µm are used: zinc sulfide 2.2520, zinc selenide
  2.4332, calcium fluoride 1.4097. With them the image falls within 0.05 mm of the detector.
- The iris is 1 inch in front of the detector, so F/2 means a diameter of 0.5 inch.
- Rays traced back from the detector: 0.19 inch from the center belongs to 5 degrees below the
  horizon and 0.1 inch to 19 degrees above it. The text prints -5 to +30 degrees.
- Only a ring of the picture is used. The printed focal length of 0.20 inch is the image height per
  angle in this ring, not that of rays near the axis.
- The image height is half of the 480 pixels of 0.0008 inch.
- The table does not list the 1 inch between iris and detector; it is that of table 4, which has the
  same lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
