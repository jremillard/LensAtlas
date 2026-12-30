# Laser printer optics with a turning lens mirror, 4 elements

- lens: US5781323A/example-1
- source: US5781323A
- example: Example 1, tables 1 and 2 in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, toroid, asphere
- materials: refractive index
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

The whole light path of a small laser printer, by Seiko Epson, from the laser to the drum. In place
of a polygon mirror a small block of glass turns: the light goes in through one curved face, is
reflected inside and leaves through another curved face. Only one plastic lens follows.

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

- Object at a distance of 11.579 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 2.
- Field: not given in the text.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.8 | 1.67501 | stop, collimator |
| 2 | sphere | -8.438 | 8 | air |  |
| 3 | toroid | y: infinity, x: 36.024 | 3 | 1.78565 | cylinder lens |
| 4 | sphere | infinity | 31 | air |  |
| 5 | toroid | y: -32.415, x: infinity | 9 | 1.78565 | lens mirror, front face |
| 6 | sphere | infinity | 9 | 1.78565 | place of the reflecting face |
| 7 | toroid | y: -39.216, x: infinity | 18 | air | lens mirror, back face |
| 8 | toroid | y: 28.253, x: infinity | 5.5 | 1.51929 | imaging lens, asphere |
| 9 | toroid | y: 32.639, x: -11.094 | 107.5 | air | asphere |
| 10 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -1 | -4.1423E-05 | 7.1621E-08 | -8.4567E-11 | 5.7009E-14 | -1.6817E-17 |
| 9 | -1 | -3.6882E-05 | 5.611E-08 | -6.0091E-11 | 3.6919E-14 | -1.0085E-17 |

Change of the radius across the scan line:

| surface | B2 | B4 | B6 | B8 | B10 |
|---|---|---|---|---|---|
| 9 | -2.4465E-02 | 5.5392E-05 | -8.6276E-08 | 7.7456E-11 | -2.7384E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_y | distance of the focus along the scan line from surface 9 | middle of the scan | 107.5 | mm | 1 | printed | d_10 in table 1 |
| image_x | distance of the focus across the scan line from surface 9 | middle of the scan | 107.5 | mm | 0.3 | printed | d_10 in table 1 |
| convergence | distance from surface 8 to the point where the beam along the scan line would come together without the last lens | middle of the scan | 213.86 | mm | 0.4 | printed | text of example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is the straight light path at the middle of the scan, without the fold inside the
  turning block. The block turns by 25.6 degrees to each side (printed: 2ω = 51.2°) and sweeps the
  beam. That motion is not listed here.
- Along the scan line the focus lies 0.7 mm behind the drum at the middle; the patent prints a
  curvature of the field within 2.0 mm. Across the scan line it lies 0.1 mm behind it.
- The printed full width of the light at the first surface is 2.14 mm across the scan line and 1.96
  mm along it.
- The text does not print the wavelength; 0.78 um is an assumption. The indices are printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
