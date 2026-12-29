# Wide-angle projection lens for a large liquid crystal panel, f = 172.16 mm, F/7

- lens: US7009777B2/table-1b
- source: US7009777B2
- example: example of table 1B, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 172.16
- f_number: 7.0
- half_field_deg: 44.89
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a flat projection television or monitor with a large liquid crystal panel (380 mm
diagonal), by 3M. It covers a full angle of about 90 degrees and is short and light for its focal
length, with plastic aspheres at both ends. The table runs from the screen to the panel. The large
Fresnel lens in front of the panel is not in the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 741.35 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.89 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.259 | 7 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 2 | 36.938 | 32.61 | air | asphere |
| 3 | 193.131 | 6 | 1.76859 / 26.5 | S-TIH14 |
| 4 | 594.37 | 23.87 | air |  |
| 5 | infinity | 9.63 | air | aperture stop |
| 6 | 250 | 24 | 1.73233 / 54.7 | S-LAL18 |
| 7 | -46.513 | 3.5 | 1.59667 / 35.3 | S-FTM16 |
| 8 | -464 | 19.06 | air |  |
| 9 | -324.473 | 3.5 | 1.53430 / 48.8 | S-TIL6 |
| 10 | 324.473 | 4.74 | air |  |
| 11 | -149.557 | 7.26 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 12 | -78.406 | 228.3047 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.590606 | -7.64064E-08 | -1.92073E-12 | 7.04605E-15 | -2.42321E-18 | 0 |
| 2 | -2.470352 | 3.07379E-06 | -1.05632E-09 | 4.48346E-13 | -2.99183E-17 | -2.22559E-20 |
| 11 | -4.135202 | 4.59146E-07 | 5.19531E-10 | 4.47263E-14 | 3.42868E-17 | -4.14616E-20 |
| 12 | -2.442999 | 4.71005E-07 | 2.63157E-10 | 4.74425E-13 | -1.15771E-16 | -2.26009E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length without the Fresnel lens |  | 172.16 | mm | 1.19 | printed | Table 1B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Fresnel lens, the polarizer and the cover glass in front of the panel are left out. The patent
  says that they are not part of the projection lens, and a Fresnel surface has no simple form in
  this format. It is a flat plate of 2.4 mm acrylic with a focal length of about 283 mm, 212.22 mm
  behind the last surface.
- With these parts the calculated focal length is 190.41 mm (printed 190.62) and the magnification
  -0.2401 (printed 1/4.06 = -0.2463). So the whole table was checked. Without them the image is
  larger and a few mm closer.
- The patent names the glasses (Ohara names). Their indices come from the formulas of the makers in
  the refractiveindex.info data, at the e line. 1.4938 is used for acrylic, its usual value at this
  line. The wavelength of the patent is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
