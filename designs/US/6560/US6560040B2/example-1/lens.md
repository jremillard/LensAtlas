# Single plastic lens with a stop inside, F/2.8

- lens: US6560040B2/example-1
- source: US6560040B2
- example: Example 1
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.8
- half_field_deg: 29.15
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
- Entrance pupil diameter 1.615.
- Half field: 29.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.423 | 0.27 | 1.518/56 | asphere |
| 2 | infinity | 0.5 | 1.518/56 | stop, inside the block |
| 3 | infinity | 1.23 | 1.518/56 | end of the hole of the stop |
| 4 | -1.981 | 0 | air | asphere |
| 5 | infinity | 1 | 1.5168/64.2 | cover glass |
| 6 | infinity | 4.177 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.1183E-02 | 2.585E-01 | -4.9201E-01 | 2.8931E-01 |
| 4 | -1.36195 | -1.8307E-02 | -4.229E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 4.177 | mm | 0.06 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the stop as a slanted hole inside the block, between surfaces 2 and 3. The
  narrowest place is taken to be surface 2.
- The focal length is not printed. Calculated it is 4.52 mm.
- The patent prints d = 2.8931 (the term r¹⁰) for the first surface. The power of ten is wrong: at
  F/2.8 the light would not come together at all (208 waves). With 0.28931 it does (0.4 waves, blur
  16 µm).
- The focus for parallel light is 0.05 mm behind the printed place of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
