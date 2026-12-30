# Short-throw projection lens with a mirror, f/4, comparative example 2

- lens: US11181724B2/comparative-example-2
- source: US11181724B2
- example: Tables 11 and 12 in text.md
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
| 4 | sphere | 165.68 | 2.6 | 1.8459 / 36.85 | element 1 |
| 5 | sphere | -34.2 | 0.15 | air |  |
| 6 | even asphere | 10.79 | 2 | 1.4875 / 70.24 | element 2 |
| 7 | even asphere | 14.72 | 0.15 | air |  |
| 8 | sphere | 8.93 | 4.5 | 1.497 / 81.61 | element 3 |
| 9 | sphere | -31.21 | 0.15 | air |  |
| 10 | sphere | 81.79 | 0.7 | 1.883 / 40.81 | element 4 |
| 11 | sphere | 9.61 | 4.03 | 1.497 / 81.61 | cemented, element 5 |
| 12 | sphere | -8.49 | 0.7 | 1.834 / 37.35 | cemented, element 6 |
| 13 | sphere | 11.8 | 4.1 | air |  |
| 14 | sphere | -2343.3 | 1.73 | 1.6247 / 41.15 | element 7 |
| 15 | sphere | -9.29 | 0 | air |  |
| 16 | sphere | infinity | 7.03 | air | stop |
| 17 | sphere | 44.61 | 2.36 | 1.4964 / 77.95 | element 8 |
| 18 | sphere | -32 | 3.04 | air |  |
| 19 | sphere | 16.52 | 6.27 | 1.4875 / 70.44 | element 9 |
| 20 | sphere | -27.85 | 2.09 | air |  |
| 21 | even asphere | -12.81 | 0.7 | 1.8083 / 40.92 | element 10 |
| 22 | even asphere | 24.84 | 6.21 | air |  |
| 23 | sphere | -27.88 | 4 | 1.4875 / 82 | element 11 |
| 24 | sphere | -12.62 | 0.15 | air |  |
| 25 | sphere | -24.32 | 2 | 1.9258 / 22.88 | element 12 |
| 26 | sphere | -18.87 | 2 | air |  |
| 27 | even asphere | -14.07 | 4.71 | 1.5094 / 56.42 | element 13 |
| 28 | even asphere | -19.61 | 56.4 | air |  |
| 29 | even asphere | -36.22 | -159.4 | mirror | mirror |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 0 | 0 | -5.706E-07 | -1.098E-08 | -2.278E-10 | 0 | 0 | 0 |
| 7 | -1.216 | 0 | 0 | 3.001E-04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | -4.933 | 0 | 0 | -1.611E-04 | 0 | 8.587E-07 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 | -8.134E-05 | 0 | 3.585E-07 | 0 | 0 | 0 | 0 | 0 |
| 27 | 0.215 | -1.709E-02 | 5.94E-04 | -3.157E-05 | 1.152E-05 | 1.415E-06 | -6.378E-09 | -8.733E-11 | 2.072E-13 | 6.144E-15 | -3.089E-17 |
| 28 | 0.229 | -6.021E-04 | 8.56E-04 | -6.24E-05 | 9.612E-06 | 6.093E-07 | -2.447E-09 | -1.502E-11 | 3.246E-14 | 4.017E-16 | -1.349E-18 |
| 29 | -7.774 | -1.374E-02 | 1.015E-04 | -5.67E-06 | 0 | 6.852E-09 | -8.835E-12 | 6.427E-15 | -2.632E-18 | 4.336E-22 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | picture of 30 inches | 1.82 | mm | 0.012 | printed | Table 13 in text.md |
| y | height of the picture on the screen (30 inches from a display of 0.37 inch) | object height 7.4 | 600 | mm | 7 | printed | Tables and text in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the display to the screen, as in the patent. A real picture lies between the
  lenses and the mirror.
- The patent gives the focal length for several picture sizes (21 to 200 inches). The spaces of the
  table follow the value for 30 inches: the magnification is 81.2 by real rays, and a 30 inch
  picture of the 0.37 inch display needs 81.1. The spaces for other sizes are not printed; surfaces
  17 to 22 move for them.
- The picture lies on one side of the axis only: display points from about 1.4 to 7.4 mm from the
  axis are used.
- At the outermost display point (7.4 mm) the rays at one edge of the light cone miss the picture;
  they pass the edge of the first aspheric element, where a rim must stop them.
- Planes without a function in the table are left out and their spaces added. The table does not
  name the stop; it lies between the first and second group, at the plane where the light of
  parallel middle rays crosses the axis.
- Some cells of the table of aspheric terms are empty and the text does not tell which. The places
  were found by real rays: only this order gives a sharp picture without distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
