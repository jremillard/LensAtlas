# Zoom lens for a projector, telecentric to the panel, 7 elements, 77 to 147 mm

- lens: US7130131B2/embodiment-2
- source: US7130131B2
- example: Numerical Embodiment 2 in text.md
- type: projection zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 77 to 147
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 7
elements and 1 aspheric surface. The focal length is 77 to 147 mm. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Aperture: 40 mm diameter at the stop.
- Field: object heights up to 8.89.
- Image plane: the last thickness is the paraxial image of the object. The patent prints 240 mm.

| position | focal length | magnification | object distance | d4 | d8 | d14 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 77 | -3.131 | 61.03007 | 3.47412 | 8.12991 | 65.2131 | 241.1814 |
| 2 | 94.4999 | -2.541 | 56.64552 | 5.61144 | 31.3216 | 44.2686 | 240.1748 |
| 3 | 112 | -2.138 | 52.51893 | 4.12443 | 50.62577 | 30.578 | 239.4158 |
| 4 | 129.5 | -1.849 | 48.51087 | 2.06164 | 67.61361 | 19.6611 | 239.3367 |
| 5 | 147 | -1.63 | 45 | 0.1 | 82.74717 | 10 | 239.4276 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.049535 | 5.32537076 | 1.67857 / 31.52 | element 1 |
| 2 | -105.88438 | 0.1 | air |  |
| 3 | 66.5301578 | 4.31209486 | 1.552182 / 64.51 | element 2 |
| 4 | -474.56118 | d4 | air |  |
| 5 | 209.288548 | 3.33177623 | 1.639779 / 50.5 | element 3 |
| 6 | -165.17303 | 0.1 | air |  |
| 7 | -154.23578 | 3 | 1.751253 / 31.85 | element 4 |
| 8 | 54.3591895 | d8 | air |  |
| 9 | -24.569351 | 6.53898192 | 1.734222 / 30.78 | element 5 |
| 10 | 200.404503 | 0.84536955 | air |  |
| 11 | 779.646588 | 6.9068419 | 1.743972 / 44.85 | element 6 |
| 12 | -54.436596 | 0.1 | air |  |
| 13 | 398.509445 | 11.592392 | 1.648215 / 55.39 | element 7 |
| 14 | -37.966694 | d14 | air | asphere |
| 15 | infinity | d15 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.0976 | 1.0827E-06 | 1.6833E-10 | 5.4236E-13 | -2.7309E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77 | mm | 0.308 | printed | Numerical Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 94.4999 | mm | 0.378 | printed | Numerical Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 112 | mm | 0.448 | printed | Numerical Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 129.5 | mm | 0.518 | printed | Numerical Embodiment 2 in text.md |
| f_5 | focal length | position 5 | 147 | mm | 0.588 | printed | Numerical Embodiment 2 in text.md |
| image_1 | paraxial image of the object from the last surface | position 1 | 240 | mm | 2 | printed | Numerical Embodiment 2 in text.md |
| image_2 | paraxial image of the object from the last surface | position 2 | 240 | mm | 2 | printed | Numerical Embodiment 2 in text.md |
| image_3 | paraxial image of the object from the last surface | position 3 | 240 | mm | 2 | printed | Numerical Embodiment 2 in text.md |
| image_4 | paraxial image of the object from the last surface | position 4 | 240 | mm | 2 | printed | Numerical Embodiment 2 in text.md |
| image_5 | paraxial image of the object from the last surface | position 5 | 240 | mm | 2 | printed | Numerical Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object is the liquid crystal panel, up to 8.89 mm from the axis. The image lies 240 mm behind the
  stop and stays there at all zoom positions, as printed.
- The numerical aperture is that at the image: the stop has a diameter of 40 mm. The magnifications
  are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
