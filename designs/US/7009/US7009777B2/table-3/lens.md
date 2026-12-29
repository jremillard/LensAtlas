# Wide-angle projection lens for a large liquid crystal panel, f = 156.4 mm, F/6

- lens: US7009777B2/table-3
- source: US7009777B2
- example: example of table 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 156.4
- f_number: 6.0
- half_field_deg: 44.0
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a flat projection television or monitor with a large liquid crystal panel (330 mm
diagonal), by 3M. It covers a full angle of about 88 degrees and is short and light for its focal
length, with plastic aspheres at both ends. The table runs from the screen to the panel. The large
Fresnel lens in front of the panel is not in the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 646.85 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.015 | 5 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 2 | 38.212 | 16.292 | air | asphere |
| 3 | 62.137 | 6.728 | 1.83932 / 37.2 | S-LAH60 |
| 4 | 100.042 | 19.767 | air |  |
| 5 | infinity | 10.756 | air | aperture stop |
| 6 | 151.173 | 19 | 1.73233 / 54.7 | S-LAL18 |
| 7 | -45.686 | 3.1 | 1.65222 / 33.8 | SF2 |
| 8 | -218.093 | 7.042 | air |  |
| 9 | -117.756 | 9 | 1.53430 / 48.8 | S-TIL6 |
| 10 | 252.375 | 3.3 | air |  |
| 11 | -150.159 | 8.859 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 12 | -64.728 | 199.7166 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -8.8543 | 0 | 0 | 0 | 0 | 0 |
| 2 | -3.32606 | 5.51778E-06 | -2.56717E-09 | 1.25125E-12 | -1.53214E-16 | 0 |
| 11 | -21.02927 | 3.5781E-07 | 9.1949E-10 | 5.30768E-13 | -6.60324E-17 | -1.31481E-19 |
| 12 | -1.84682 | 8.85209E-07 | 3.49187E-10 | 1.0498E-12 | 9.44401E-17 | -2.43104E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length without the Fresnel lens |  | 156.4 | mm | 0.63 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Fresnel lens, the polarizer and the cover glass in front of the panel are left out. The patent
  says that they are not part of the projection lens, and a Fresnel surface has no simple form in
  this format. It is a flat plate of 2 mm acrylic with a focal length of about 236 mm, 180.319 mm
  behind the last surface.
- The Fresnel surface is printed as flat with a number in the column k. This number is the r^2 term
  of the surface: with it the focal length and the magnification come out as printed.
- With these parts the calculated focal length is 174.01 mm (printed 174.47) and the magnification
  -0.2543 (printed 1/3.93 = -0.2545). So the whole table was checked. Without them the image is
  larger and a few mm closer.
- The patent names the glasses (Ohara names). Their indices come from the formulas of the makers in
  the refractiveindex.info data, at the e line. 1.4938 is used for acrylic, its usual value at this
  line. The wavelength of the patent is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
