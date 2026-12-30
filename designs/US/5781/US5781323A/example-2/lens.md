# Laser printer optics with one plastic scanning lens, 3 elements

- lens: US5781323A/example-2
- source: US5781323A
- example: Example 2, tables 4 and 5 in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid, asphere
- materials: refractive index
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

The whole light path of a small laser printer, by Seiko Epson, from the laser to the drum. A flat
mirror turns and sweeps the beam. One plastic lens focuses it on the drum; both of its faces are
aspheric along the scan line, and the back face changes its curve across the line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(y) = Rs + B2 y² + B4 y⁴ + …. The radius cell
  has Rs, the value on the axis.
- Refractive index is at the wavelength of the laser, which the text does not print.

## System

- Object at a distance of 4.757 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.5.
- Field: not given in the text.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.5 | 1.675 | stop, collimator |
| 2 | sphere | -4.219 | 10 | air |  |
| 3 | toroid | y: infinity, x: 21.461 | 3 | 1.51118 | cylinder lens |
| 4 | sphere | infinity | 40 | air |  |
| 5 | sphere | infinity | 40 | air | place of the turning mirror |
| 6 | toroid | y: 355.146, x: infinity | 13 | 1.48624 | imaging lens, asphere |
| 7 | toroid | y: -91.105, x: -17.8 | 147 | air | asphere |
| 8 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -113.21 | 2.979E-09 | -3.149E-13 | -1.301E-15 | -5.6229E-19 |
| 7 | -0.099 | -1.6901E-08 | -2.4712E-12 | -3.1711E-16 | -1.0642E-19 |

Change of the radius across the scan line:

| surface | B2 | B4 | B6 | B8 | B10 |
|---|---|---|---|---|---|
| 7 | -1.2391E-03 | 2.4757E-07 | 4.9306E-11 | -4.668E-14 | 1.3036E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| line_focus | distance from surface 4 to the focus across the scan line, which falls on the turning mirror |  | 40 | mm | 0.1 | printed | d_5 in table 4 |
| image_x | distance of the focus across the scan line from surface 7 | middle of the scan | 147 | mm | 0.6 | printed | d_8 in table 4 |
| image_y | distance of the focus along the scan line from surface 7 | middle of the scan | 147 | mm | 2.6 | printed | d_8 in table 4, field curvature within 2.1 mm in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is the straight light path at the middle of the scan. The mirror at surface 5 turns by
  20.1 degrees to each side (printed: 2ω = 40.2°), which sweeps the beam by 40.2 degrees; that
  motion is not listed here.
- Check over the scan: along the line the focus lies 2.2, 0.4 and 0.1 mm behind the drum at 0, 20
  and 40.2 degrees, across it 0.32, 0.31 and 0.29 mm. The patent prints 2.1 mm and 0.1 mm for the
  curvature of the field. The light point lands 106.1 mm from the middle at the end.
- The printed full width of the light at the first surface is 1.25 mm across the scan line and 1.50
  mm along it.
- The text does not print the wavelength; 0.78 um is an assumption that fits the index of 1.51118 of
  the glass BK7.
- The table was read by an AI from the text of the patent and traced before it was taken.
