# Short-throw projection lens with a mirror, f/4, example 3

- lens: US11181724B2/example-3
- source: US11181724B2
- example: Tables 14 and 15 in text.md
- type: projection lens with mirror
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a 0.37 inch display with 13 lenses and an aspheric concave mirror. By Sony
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
- Stop: surface 16.
- Numerical aperture at the object 0.125.
- Field: object heights up to 7.4.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.1 | 1.4584 / 67.82 | cover glass |
| 2 | sphere | infinity | 8.6 | 1.8052 / 25.46 | prism |
| 3 | sphere | infinity | 3.3 | air |  |
| 4 | sphere | 27.98 | 3.6 | 1.6485 / 47.72 | element 1 |
| 5 | sphere | -44 | 0.15 | air |  |
| 6 | even asphere | 10.4 | 3 | 1.4875 / 70.24 | element 2 |
| 7 | even asphere | 28.76 | 0.15 | air |  |
| 8 | sphere | 15 | 3.5 | 1.497 / 81.61 | element 3 |
| 9 | sphere | -29.32 | 0.736 | air |  |
| 10 | sphere | -97.57 | 0.7 | 1.883 / 40.81 | element 4 |
| 11 | sphere | 7.14 | 3.97 | 1.497 / 81.61 | cemented, element 5 |
| 12 | sphere | -6.53 | 0.7 | 1.834 / 37.35 | cemented, element 6 |
| 13 | sphere | 12.9 | 3.06 | air |  |
| 14 | sphere | 76.21 | 1.92 | 1.5567 / 41.83 | element 7 |
| 15 | sphere | -7.58 | 0 | air |  |
| 16 | sphere | infinity | 7.94 | air | stop |
| 17 | sphere | 60.68 | 2.73 | 1.4876 / 81.9 | element 8 |
| 18 | sphere | -19.28 | 5.42 | air |  |
| 19 | sphere | 14.48 | 3.84 | 1.4875 / 70.44 | element 9 |
| 20 | sphere | -118.17 | 3.48 | air |  |
| 21 | even asphere | -10.86 | 0.7 | 1.8083 / 40.92 | element 10 |
| 22 | even asphere | 59.84 | 5.3 | air |  |
| 23 | sphere | -15.01 | 3.3 | 1.4875 / 82 | element 11 |
| 24 | sphere | -13.37 | 0.15 | air |  |
| 25 | sphere | -19.57 | 3.3 | 1.6216 / 31.96 | element 12 |
| 26 | sphere | -18.35 | 0.7 | air |  |
| 27 | even asphere | -16.13 | 3.06 | 1.5094 / 56.42 | element 13 |
| 28 | even asphere | -18.96 | 56.4 | air |  |
| 29 | even asphere | -28.89 | -160.18 | mirror | mirror |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 0 | 0 | -3.845E-07 | 1.798E-09 | -2.825E-10 | 0 | 0 | 0 |
| 7 | -0.641 | 0 | 0 | 2.302E-04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | -3.704 | 0 | 0 | -2.524E-04 | 0 | 1.231E-06 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 | -1.561E-04 | 0 | 4.936E-07 | 0 | 0 | 0 | 0 | 0 |
| 27 | -0.07 | 2.122E-03 | 5.143E-04 | 4.143E-05 | 1.049E-05 | 6.62E-07 | -6.139E-09 | -4.261E-11 | 2.029E-13 | 3.408E-15 | -2.155E-17 |
| 28 | 1.178 | 3.028E-03 | 1.017E-03 | -3.603E-05 | 1.26E-05 | 8.639E-07 | -4.115E-09 | -2.703E-11 | 1.539E-13 | 1.663E-15 | -9.494E-18 |
| 29 | -5.98 | -1.297E-02 | 1.035E-04 | -6.184E-06 | 0 | 6.493E-09 | -8.609E-12 | 6.408E-15 | -2.685E-18 | 4.192E-22 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | picture of 30 inches | 1.85 | mm | 0.012 | printed | Table 16 in text.md |
| y | height of the picture on the screen (30 inches from a display of 0.37 inch) | object height 7.4 | 600 | mm | 7 | printed | Tables and text in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the display to the screen, as in the patent. A real picture lies between the
  lenses and the mirror.
- The patent gives the focal length for several picture sizes (21 to 200 inches). The spaces of the
  table follow the value for 30 inches: the magnification is 81.1 by real rays, and a 30 inch
  picture of the 0.37 inch display needs 81.1. The spaces for other sizes are not printed; surfaces
  17 to 22 move for them.
- The picture lies on one side of the axis only: display points from about 1.4 to 7.4 mm from the
  axis are used.
- The picture is sharp up to the outermost display point.
- Planes without a function in the table are left out and their spaces added. The table does not
  name the stop; it lies between the first and second group, at the plane where the light of
  parallel middle rays crosses the axis.
- Some cells of the table of aspheric terms are empty and the text does not tell which. The places
  were found by real rays: only this order gives a sharp picture without distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
