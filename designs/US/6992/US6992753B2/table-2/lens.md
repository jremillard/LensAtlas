# Lithography lens of quartz glass and calcium fluoride for 193 nm

- lens: US6992753B2/table-2
- source: US6992753B2
- example: Table 2, FIG. 2, in text.md
- type: lithography, lenses
- elements: 22
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. It has 22 lenses and no
mirror. Most are of quartz glass. Those that get the strongest light, near the wafer and at the
waist, are of calcium fluoride, because quartz glass gets denser there after billions of laser
pulses. Five surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.56033 and CaF2 1.50146.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 56.547 from surface 1.
- Stop: surface 31.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.701.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 386.19988 | 19.3836 | SiO2 |  |
| 2 | 176.11882 | 40.5368 | air | asphere |
| 3 | -120.27019 | 14.84418 | SiO2 |  |
| 4 | -752.34031 | 16.94739 | air |  |
| 5 | -193.68926 | 43.95744 | SiO2 |  |
| 6 | -193.11849 | 1.49881 | air |  |
| 7 | -800.41178 | 40.72524 | SiO2 |  |
| 8 | -241.01622 | 1.71589 | air |  |
| 9 | 665.86187 | 50.78774 | SiO2 |  |
| 10 | -543.47444 | 2.80038 | air |  |
| 11 | 299.94622 | 49.58076 | SiO2 |  |
| 12 | infinity | 1.02804 | air |  |
| 13 | 280.05078 | 35.5814 | SiO2 |  |
| 14 | 1031.33951 | 0.96637 | air | asphere |
| 15 | 254.95106 | 30.21404 | CaF2 |  |
| 16 | 625.47047 | 30.5666 | air |  |
| 17 | 760.28968 | 19.1469 | SiO2 |  |
| 18 | 144.33889 | 30.26912 | air |  |
| 19 | -387.19169 | 14.93546 | SiO2 |  |
| 20 | 171.27822 | 88.21994 | air | asphere |
| 21 | -128.87969 | 26.37371 | SiO2 |  |
| 22 | 804.56997 | 21.67043 | air |  |
| 23 | -568.56534 | 51.55244 | SiO2 |  |
| 24 | 956.2768 | 10.22974 | air | asphere |
| 25 | infinity | 35.85153 | CaF2 |  |
| 26 | -249.55109 | 0.95857 | air |  |
| 27 | infinity | 41.59329 | CaF2 |  |
| 28 | -262.54616 | 13.12952 | air |  |
| 29 | 289.97809 | 56.2604 | SiO2 |  |
| 30 | 1741.16072 | 23.41975 | air |  |
| 31 | infinity | 3.55767 | air |  |
| 32 | infinity | 15.04007 | SiO2 |  |
| 33 | 277.04146 | 34.69651 | air |  |
| 34 | 533.64771 | 48.11803 | SiO2 |  |
| 35 | -472.16456 | 15.66299 | air |  |
| 36 | infinity | 33.04508 | SiO2 |  |
| 37 | -487.18119 | 2.64145 | air |  |
| 38 | 199.0587 | 42.54712 | SiO2 |  |
| 39 | 434.43189 | 3.67554 | air |  |
| 40 | 169.01722 | 49.50387 | SiO2 |  |
| 41 | 298.66572 | 1.67775 | air | asphere |
| 42 | 154.30305 | 45.98675 | CaF2 |  |
| 43 | 521.18603 | 5.74402 | air |  |
| 44 | infinity | 60.36445 | CaF2 |  |
| 45 | 1664.80044 | 11.12816 | air |  |

SiO2 is fused silica with the index 1.56033; CaF2 is calcium fluoride with the index 1.50146.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.043917E-07 | 1.99367E-12 | -6.185713E-17 | 1.5567064E-21 | 0 | 0 |
| 14 | 0 | 4.1696586E-09 | 5.1370783E-14 | -6.3648136E-19 | 1.1298308E-23 | 0 | 0 |
| 20 | 0 | 1.6668944E-08 | 4.1932499E-13 | -1.8017385E-17 | -1.3479851E-21 | 0 | 0 |
| 24 | 0 | 3.6207859E-08 | -6.8092138E-13 | -1.284953E-17 | 9.1654745E-22 | -1.2379453E-26 | 0 |
| 41 | 0 | -1.7943845E-08 | 1.5113875E-13 | -1.5173149E-18 | -5.3768657E-22 | 1.9572269E-26 | -5.6034618E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface of the table |  | 11.12816 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints two surfaces side by side, and the single term C5 (A12) = -0.12379453E-25 below
  them stands under surface 20. It belongs to surface 24: only so is the image sharp, with a blur of
  about 0.1 micrometer everywhere in the field instead of 16 to 30.
- Stop: the table does not name it. The separate plane in the wide part of the beam is taken.
- The distance of the reticle is not printed. With 56.547 mm the image is at the printed place, and
  the magnification is then 0.25000 by itself.
- The numerical aperture is not printed. With 0.75 at the image the beam just fills the printed
  heights of the lenses.
- Field: the printed height at the image plane.
- Magnification: calculated from the table, not printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
