# Short-throw projection lens with a mirror, f/4, example 2

- lens: US11181724B2/example-2
- source: US11181724B2
- example: Tables 8 and 9 in text.md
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
| 4 | sphere | 29.16 | 3.6 | 1.5968 / 46.02 | element 1 |
| 5 | sphere | -43.47 | 0.8 | air |  |
| 6 | even asphere | 9.93 | 3 | 1.4875 / 70.24 | element 2 |
| 7 | even asphere | 29.69 | 0.3 | air |  |
| 8 | sphere | 12.34 | 3.5 | 1.497 / 81.61 | element 3 |
| 9 | sphere | -28.82 | 0.295 | air |  |
| 10 | sphere | -185.62 | 0.7 | 1.883 / 40.81 | element 4 |
| 11 | sphere | 9.06 | 3.68 | 1.497 / 81.61 | cemented, element 5 |
| 12 | sphere | -7.14 | 0.7 | 1.834 / 37.35 | cemented, element 6 |
| 13 | sphere | 10.58 | 2.99 | air |  |
| 14 | sphere | 81.3 | 1.89 | 1.5728 / 41.17 | element 7 |
| 15 | sphere | -7.48 | 0 | air |  |
| 16 | sphere | infinity | 7.66 | air | stop |
| 17 | sphere | 66.91 | 2.62 | 1.4977 / 62.9 | element 8 |
| 18 | sphere | -18.58 | 1.94 | air |  |
| 19 | sphere | 15.09 | 3.13 | 1.4875 / 70.44 | element 9 |
| 20 | sphere | -167.15 | 3.16 | air |  |
| 21 | even asphere | -9.54 | 0.7 | 1.8083 / 40.92 | element 10 |
| 22 | even asphere | 59.37 | 5.58 | air |  |
| 23 | sphere | -14.86 | 3.3 | 1.4875 / 70.44 | element 11 |
| 24 | sphere | -12.86 | 0.15 | air |  |
| 25 | sphere | -20.74 | 3.3 | 1.7013 / 51.23 | element 12 |
| 26 | sphere | -17.12 | 0.7 | air |  |
| 27 | even asphere | -16.56 | 3 | 1.5094 / 56.42 | element 13 |
| 28 | even asphere | -18.92 | 56.4 | air |  |
| 29 | even asphere | -25.49 | -157.25 | mirror | mirror |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 0 | 0 | -7.573E-07 | 9.201E-09 | -4.537E-10 | 0 | 0 | 0 |
| 7 | 0.574 | 0 | 0 | 2.458E-04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | -3.625 | 0 | 0 | -2.707E-04 | 0 | 1.699E-06 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 | -1.294E-04 | 0 | 6.53E-07 | 0 | 0 | 0 | 0 | 0 |
| 27 | -0.087 | 4.454E-03 | 5.823E-04 | 4.292E-05 | 1.046E-05 | 6.656E-07 | -6.061E-09 | -4.315E-11 | 1.901E-13 | 3.339E-15 | -2.049E-17 |
| 28 | 1.195 | 2.533E-03 | 1.048E-03 | -2.991E-05 | 1.314E-05 | 8.872E-07 | -4.277E-09 | -2.876E-11 | 1.453E-13 | 1.644E-15 | -9.347E-18 |
| 29 | -5.557 | -1.296E-02 | 1.091E-04 | -6.111E-06 | 0 | 6.308E-09 | -8.667E-12 | 6.501E-15 | -2.585E-18 | 3.193E-22 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | picture of 30 inches | 1.84 | mm | 0.012 | printed | Table 10 in text.md |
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
- At the outermost display point (7.4 mm) the rays at one edge of the light cone miss the picture;
  they pass the edge of the first aspheric element, where a rim must stop them.
- Planes without a function in the table are left out and their spaces added. The table does not
  name the stop; it lies between the first and second group, at the plane where the light of
  parallel middle rays crosses the axis.
- Some cells of the table of aspheric terms are empty and the text does not tell which. The places
  were found by real rays: only this order gives a sharp picture without distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
