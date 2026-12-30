# Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.75

- lens: US6097537A/example-5
- source: US6097537A
- example: Working example 5, Tables 5A and 5B, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light passes a group of
lenses twice, there and back from a concave mirror, and makes an image beside the axis. A second
group, with the stop inside, focuses it on the wafer. Lenses of fused silica and calcium fluoride,
two aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.56033.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 85.1 from surface 1.
- Stop: surface 47.
- Numerical aperture at the object 0.1875.
- Field: object heights up to 70.36.
- Image: surface 60, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 105 | SiO2 |  |
| 2 | sphere | infinity | -15 | mirror | flat mirror, drawn straight |
| 3 | sphere | infinity | -5 | air |  |
| 4 | sphere | -1788.71639 | -29 | SiO2 |  |
| 5 | sphere | 419.30758 | -0.0972 | air |  |
| 6 | sphere | -310.64095 | -33 | SiO2 |  |
| 7 | sphere | -2807.83665 | -152.548704 | air |  |
| 8 | sphere | 287.16506 | -27 | SiO2 |  |
| 9 | sphere | 255.4824 | -0.2 | air |  |
| 10 | sphere | -367.1481 | -17 | SiO2 |  |
| 11 | sphere | -141.19742 | -14.911131 | air |  |
| 12 | sphere | -398.90704 | -19 | SiO2 |  |
| 13 | sphere | -608.94218 | -18.6 | air |  |
| 14 | sphere | 232.39912 | -17 | SiO2 |  |
| 15 | sphere | 1698.12647 | -15.952383 | air |  |
| 16 | sphere | -327.74499 | -25 | SiO2 |  |
| 17 | sphere | 6237.96729 | -61.535574 | air |  |
| 18 | sphere | 166.40938 | -18 | SiO2 |  |
| 19 | sphere | 395.75289 | -55.022688 | air |  |
| 20 | sphere | 301.44131 | 55.022688 | mirror | concave mirror |
| 21 | sphere | 395.75289 | 18 | SiO2 |  |
| 22 | sphere | 166.40938 | 61.535574 | air |  |
| 23 | sphere | 6237.96729 | 25 | SiO2 |  |
| 24 | sphere | -327.74499 | 15.952383 | air |  |
| 25 | sphere | 1698.12647 | 17 | SiO2 |  |
| 26 | sphere | 232.39912 | 18.6 | air |  |
| 27 | sphere | -608.94218 | 19 | SiO2 |  |
| 28 | sphere | -398.90704 | 14.911131 | air |  |
| 29 | sphere | -141.19742 | 17 | SiO2 |  |
| 30 | sphere | -367.1481 | 0.2 | air |  |
| 31 | sphere | 255.4824 | 27 | SiO2 |  |
| 32 | sphere | 287.16506 | 152.548704 | air |  |
| 33 | sphere | -2807.83665 | 33 | SiO2 |  |
| 34 | sphere | -310.64095 | 0.0972 | air |  |
| 35 | sphere | 419.30758 | 29 | SiO2 |  |
| 36 | sphere | -1788.71639 | 303.707152 | air |  |
| 37 | even asphere | -20585.21661 | 32 | SiO2 |  |
| 38 | sphere | -292.08517 | 141.774594 | air |  |
| 39 | sphere | -331.57665 | 21 | SiO2 |  |
| 40 | sphere | 380 | 6.239286 | air |  |
| 41 | sphere | 615.03205 | 45 | SiO2 |  |
| 42 | sphere | -350.96686 | 195.254624 | air |  |
| 43 | sphere | -860.60392 | 24 | SiO2 |  |
| 44 | sphere | 277.65121 | 2.310597 | air |  |
| 45 | sphere | 304.3478 | 56 | SiO2 |  |
| 46 | sphere | -515.18847 | 46.552459 | air |  |
| 47 | sphere | infinity | 18.195879 | air |  |
| 48 | sphere | 226.73175 | 25 | SiO2 |  |
| 49 | even asphere | 231.03852 | 11.577787 | air |  |
| 50 | sphere | 282.73561 | 40 | SiO2 |  |
| 51 | sphere | -1674.49168 | 4.412329 | air |  |
| 52 | sphere | 169.98274 | 48 | SiO2 |  |
| 53 | sphere | 1665.64536 | 63.416012 | air |  |
| 54 | sphere | 124.88297 | 33 | SiO2 |  |
| 55 | sphere | 711.33878 | 8.237993 | air |  |
| 56 | sphere | 2405.86425 | 12 | SiO2 |  |
| 57 | sphere | 164.1705 | 0.1 | air |  |
| 58 | sphere | 117.66988 | 45 | SiO2 |  |
| 59 | sphere | 1593.84226 | 6 | air |  |
| 60 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 37 | 0 | -8.88458E-09 | 5.5725E-15 | -3.1404E-19 | -4.62916E-23 |
| 49 | 0 | 1.68833E-08 | 1.72714E-13 | 2.25018E-18 | 3.68469E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first two surfaces are a prism of fused silica, drawn as a plate.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: H is printed. The slit on the wafer is 25 mm x 6.6 mm, outside the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
