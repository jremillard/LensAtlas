# Single plastic lens with a stop inside, F/2.5

- lens: US6560040B2/example-3
- source: US6560040B2
- example: Example 3
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.5
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for phones in one piece of plastic. The stop is molded inside the block, so that both
ends work as the two halves of a lens on either side of a stop. The front is a weak hollow aspheric
surface. From Enplas.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 0.6424.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.633 | 1.5 | 1.543/56 | asphere |
| 2 | infinity | 0.5 | 1.543/56 | stop, inside the block |
| 3 | infinity | 1.5 | 1.543/56 | end of the hole of the stop |
| 4 | -0.905 | 1.8358 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 5.47406E-02 | -1.815804E-02 |
| 4 | -3.116156 | -2.16349E-01 | 5.074567E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.8358 | mm | 0.0073432 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the stop as a slanted hole inside the block, between surfaces 2 and 3. The
  narrowest place is taken to be surface 2.
- The focal length is not printed. Calculated it is 1.61 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
