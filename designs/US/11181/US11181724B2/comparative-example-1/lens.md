# Short-throw projection lens with a mirror, f/4, comparative example 1

- lens: US11181724B2/comparative-example-1
- source: US11181724B2
- example: Tables 5 and 6 in text.md
- type: projection lens with mirror
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a 0.37 inch display with 11 lenses and an aspheric concave mirror. By Sony
Corporation, from the patent "Projection optical system and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.5 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.125.
- Field: object heights up to 7.4.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.1 | 1.4584 / 67.82 | cover glass |
| 2 | sphere | infinity | 8.6 | 1.8052 / 25.46 | prism |
| 3 | sphere | infinity | 3.3 | air |  |
| 4 | sphere | 32.38 | 3.6 | 1.4939 / 79.88 | element 1 |
| 5 | sphere | -17.81 | 0.15 | air |  |
| 6 | even asphere | 7.65 | 3.58 | 1.4971 / 81.56 | element 2 |
| 7 | even asphere | 27.91 | 0.93 | air |  |
| 8 | sphere | -1292.91 | 5.1 | 1.497 / 81.61 | element 3 |
| 9 | sphere | -14.35 | 0.7 | 1.9108 / 35.25 | cemented, element 4 |
| 10 | sphere | 9.15 | 4.3 | air |  |
| 11 | sphere | 1493.61 | 1.83 | 1.605 / 49.81 | element 5 |
| 12 | sphere | -8.48 | 0 | air |  |
| 13 | sphere | infinity | 8.8 | air | stop |
| 14 | sphere | 24.95 | 3.2 | 1.4875 / 70.44 | element 6 |
| 15 | sphere | 49.23 | 0.15 | air |  |
| 16 | sphere | 12.6 | 4.41 | 1.4875 / 70.44 | element 7 |
| 17 | sphere | -28.32 | 3.54 | air |  |
| 18 | sphere | -13.53 | 0.7 | 1.882 / 37.22 | element 8 |
| 19 | sphere | 40.57 | 4.44 | air |  |
| 20 | sphere | -18.96 | 3.3 | 1.5054 / 66.08 | element 9 |
| 21 | sphere | -15.91 | 0.15 | air |  |
| 22 | sphere | -16.45 | 3.3 | 1.5662 / 39.71 | element 10 |
| 23 | sphere | -14.31 | 1.71 | air |  |
| 24 | even asphere | -12.43 | 3 | 1.5094 / 56.42 | element 11 |
| 25 | even asphere | -14.21 | 56.4 | air |  |
| 26 | even asphere | -22.85 | -254.14 | mirror | mirror |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | -0.139 | 0 | 0 | 5.991E-05 | 0 | -2.456E-06 | 0 | -6.057E-08 | 0 | -9.796E-10 | -1.529E-11 | -3.453E-13 | -9.373E-15 | -2.199E-16 | 0 |
| 7 | 17.077 | 0 | 0 | 3.016E-04 | 0 | -1.222E-05 | 0 | -1.039E-07 | 0 | -5.254E-10 | 5.628E-12 | -9.785E-13 | 0 | 0 | 0 |
| 24 | -0.045 | -2.047E-02 | -2.58E-04 | 7.154E-05 | 5.021E-06 | 3.904E-07 | 2.935E-08 | 1.753E-09 | 6.944E-11 | -7.978E-13 | -8.032E-14 | -7.479E-16 | -3.395E-18 | 1.056E-20 | 4.909E-22 |
| 25 | -0.158 | -2.134E-02 | 9.154E-05 | -1.385E-05 | 2.053E-06 | 2.737E-07 | 1.926E-08 | 9.795E-10 | 3.159E-11 | -3.372E-13 | -1.962E-14 | -1.212E-16 | -3.767E-19 | 1.59E-21 | 3.228E-23 |
| 26 | -5.4 | -1.331E-02 | 1.196E-04 | -5.891E-06 | 0 | 6.247E-09 | 0 | -8.823E-12 | 0 | 7.056E-15 | -1.498E-18 | -1.428E-21 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | picture of 50 inches | 1.83 | mm | 0.012 | printed | Table 7 in text.md |
| y | height of the picture on the screen (50 inches from a display of 0.37 inch) | object height 7.4 | 1000 | mm | 12 | printed | Tables and text in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the display to the screen, as in the patent. A real picture lies between the
  lenses and the mirror.
- The patent gives the focal length for several picture sizes (21 to 200 inches). The spaces of the
  table follow the value for 50 inches: the magnification is 135.1 by real rays, and a 50 inch
  picture of the 0.37 inch display needs 135.1. The spaces for other sizes are not printed; surfaces
  14 to 19 move for them.
- The picture lies on one side of the axis only: display points from about 1.4 to 7.4 mm from the
  axis are used.
- The light cone at the panel has the numerical aperture 0.125 (F/4).
- Planes without a function in the table are left out and their spaces added. The table does not
  name the stop; it lies between the first and second group, at the plane where the light of
  parallel middle rays crosses the axis.
- Some cells of the table of aspheric terms are empty and the text does not tell which. The places
  were found by real rays: only this order gives a sharp picture without distortion.
- Misprint corrected: A4 of surface 25 is printed -1.385E-08, read as -1.385E-05. With it the
  picture has the size for 50 inches at all heights within 0.3 % and its blur is three times
  smaller.
- For this comparative example the picture is blurred by 1 to 5 mm on the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
