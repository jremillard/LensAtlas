# Short-throw projection lens with a mirror, f/4, example 4

- lens: US11181724B2/example-4
- source: US11181724B2
- example: Tables 17 and 18 in text.md
- type: projection lens with mirror
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a 0.37 inch display with 14 lenses and an aspheric concave mirror. By Sony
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
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.1 | 1.4584 / 67.82 | cover glass |
| 2 | sphere | infinity | 8.6 | 1.8052 / 25.46 | prism |
| 3 | sphere | infinity | 3.3 | air |  |
| 4 | sphere | 60.65 | 3.6 | 1.7182 / 42.51 | element 1 |
| 5 | sphere | -34.42 | 3.61 | air |  |
| 6 | sphere | 23.85 | 4.72 | 1.4875 / 70.24 | element 2 |
| 7 | sphere | -77.98 | 0.15 | air |  |
| 8 | sphere | 9.86 | 4.4 | 1.497 / 81.61 | element 3 |
| 9 | sphere | 50.31 | 0.72 | air |  |
| 10 | sphere | -36.49 | 0.7 | 1.883 / 40.81 | element 4 |
| 11 | sphere | 6.69 | 4.22 | 1.497 / 81.61 | cemented, element 5 |
| 12 | sphere | -5.74 | 0.7 | 1.834 / 37.35 | cemented, element 6 |
| 13 | sphere | 82.23 | 2.1 | air |  |
| 14 | sphere | -115.82 | 1.91 | 1.715 / 34.53 | element 7 |
| 15 | sphere | -8.6 | 0 | air |  |
| 16 | sphere | infinity | 7.29 | air | stop |
| 17 | sphere | 451.86 | 6.5 | 1.4875 / 82 | element 8 |
| 18 | sphere | -33.49 | 16.52 | air |  |
| 19 | sphere | 17.55 | 7.3 | 1.4875 / 70.44 | element 9 |
| 20 | sphere | -24.11 | 3.03 | air |  |
| 21 | even asphere | -9.57 | 0.7 | 1.8083 / 40.92 | element 10 |
| 22 | sphere | -1239.88 | 5.95 | air |  |
| 23 | sphere | -41.6 | 3.6 | 1.6195 / 50.73 | element 11 |
| 24 | sphere | -19.89 | 0.15 | air |  |
| 25 | sphere | -59.4 | 3.3 | 1.8046 / 38.32 | element 12 |
| 26 | sphere | -22.06 | 1.09 | air |  |
| 27 | sphere | -18.85 | 1.5 | 1.5208 / 68.28 | element 13 |
| 28 | sphere | 33.26 | 4.17 | air |  |
| 29 | even asphere | 1179.8 | 2.6 | 1.5094 / 56.42 | element 14 |
| 30 | even asphere | -108.22 | 56.4 | air |  |
| 31 | even asphere | -39.26 | -159.5 | mirror | mirror |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 21 | -2.199 | 0 | 0 | -3.846E-05 | 0 | 9.127E-08 | 0 | 0 | 0 | 0 | 0 |
| 29 | -1.464e+35 | 2.448E-03 | -5.692E-04 | 3.823E-06 | 5.668E-07 | 8.864E-08 | 2.071E-10 | -2.011E-12 | -9.756E-15 | -2.759E-18 | -2.853E-20 |
| 30 | 9.828 | -1.009E-03 | -2.543E-04 | -9.942E-06 | 1.5E-06 | 1.115E-07 | 7.414E-11 | -8.156E-13 | -7.452E-15 | -2.643E-17 | 1.301E-19 |
| 31 | -9.039 | -1.331E-02 | 9.682E-05 | -5.772E-06 | 0 | 7.047E-09 | -8.858E-12 | 6.33E-15 | -2.535E-18 | 4.119E-22 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | picture of 30 inches | 1.82 | mm | 0.012 | printed | Table 19 in text.md |
| y | height of the picture on the screen (30 inches from a display of 0.37 inch) | object height 7.4 | 600 | mm | 7 | printed | Tables and text in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the display to the screen, as in the patent. A real picture lies between the
  lenses and the mirror.
- The patent gives the focal length for several picture sizes (21 to 200 inches). The spaces of the
  table follow the value for 30 inches: the magnification is 81.3 by real rays, and a 30 inch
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
- Misprint corrected: radius of surface 12 is printed 5.74, read as -5.74 (-7.14 and -6.53 in
  examples 2 and 3). As printed the focal length is 1.36 mm; with the minus sign it is 1.813
  (printed 1.82) and the picture is sharp.
- K of surface 29 is printed -1.464E+35. It makes the conic part of this face zero; the powers of r
  alone shape it.
- A12 of surface 30 is printed -7.4520-15, read as -7.4520E-15.
- The table was read by an AI from the text of the patent and traced before it was taken.
