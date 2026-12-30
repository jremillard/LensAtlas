# Miniature camera lens, 7 elements, 12 mm, f/1.8

- lens: US12461431B2/example-900
- source: US12461431B2
- example: Example 900, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 1.8
- half_field_deg: 24.6
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 7
elements and 14 aspheric surfaces. The focal length is 12 mm at f/1.8, with a half field of 24.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.906 | 0.394 | 1.64 / 23.5 | element 1, asphere |
| 2 | 3.768 | 0.058 | air | asphere |
| 3 | 4.188 | 3.007 | 1.53 / 55.7 | element 2, asphere |
| 4 | 8.601 | 0.525 | air | asphere |
| 5 | 3.979 | 0.39 | 1.66 / 20.4 | element 3, asphere |
| 6 | 3.35 | 0.102 | air | asphere |
| 7 | 5.581 | 0.677 | 1.53 / 55.7 | element 4, asphere |
| 8 | 14.85 | 1.118 | air | asphere |
| 9 | -2.549 | 0.299 | 1.66 / 20.4 | element 5, asphere |
| 10 | -3.173 | 0.222 | air | asphere |
| 11 | 1175.633 | 0.944 | 1.67 / 19.2 | element 6, asphere |
| 12 | -6.58 | 0.032 | air | asphere |
| 13 | 10.727 | 0.375 | 1.59 / 28.4 | element 7, asphere |
| 14 | 3.363 | 3.705 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 16 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.273486887807E-02 | -3.191464198306E-02 | 2.27715064117E-02 | -1.064188784687E-02 | 3.474949951756E-03 | -8.250238407638E-04 | 1.455593620265E-04 | -1.926122525589E-05 | 1.907901793275E-06 | -1.394948117941E-07 | 7.305061400292E-09 | -2.589870637833E-10 | 5.560243611761E-12 | -5.448216980417E-14 |
| 2 | 0 | 1.291123913933E-01 | -1.670449935175E-01 | 1.235004893215E-01 | -5.970665859478E-02 | 2.009958513434E-02 | -4.884403619397E-03 | 8.72513526272E-04 | -1.152445840977E-04 | 1.12064186539E-05 | -7.901080591884E-07 | 3.919204808158E-08 | -1.294032680854E-09 | 2.548304902118E-11 | -2.260838034921E-13 |
| 3 | 0 | 1.207629927496E-01 | -1.493062177908E-01 | 1.081229255185E-01 | -5.126067591832E-02 | 1.694999012211E-02 | -4.051726489958E-03 | 7.125502941973E-04 | -9.265123473397E-05 | 8.860305899125E-06 | -6.132319428606E-07 | 2.978568896766E-08 | -9.601198678759E-10 | 1.839764192597E-11 | -1.582727920685E-13 |
| 4 | 0 | 1.127975568034E-03 | -1.141323863253E-02 | 8.564279254994E-03 | -4.614033922779E-03 | 1.796487786669E-03 | -5.038070286819E-04 | 1.029683440888E-04 | -1.5470310987E-05 | 1.706199840134E-06 | -1.362068899763E-07 | 7.634445954773E-09 | -2.838924798712E-10 | 6.265676424559E-12 | -6.191094598678E-14 |
| 5 | 0 | 3.012568441552E-02 | -7.79461505797E-02 | 7.161261302664E-02 | -4.580160182714E-02 | 2.023714275775E-02 | -6.175772879709E-03 | 1.318770870562E-03 | -1.989984939634E-04 | 2.12375907495E-05 | -1.585657221338E-06 | 8.061430367225E-08 | -2.644472313987E-09 | 5.014149348701E-11 | -4.139247822378E-13 |
| 6 | 0 | 8.549415657294E-02 | -1.758342876468E-01 | 1.50244321568E-01 | -7.746803130874E-02 | 2.227793751025E-02 | -1.559617491399E-03 | -1.362563694935E-03 | 6.045163120204E-04 | -1.316030252171E-04 | 1.77726067796E-05 | -1.551000967392E-06 | 8.549420371084E-08 | -2.718768753479E-09 | 3.817442967864E-11 |
| 7 | 0 | 6.481773154121E-02 | -1.092914868903E-01 | 7.009724342517E-02 | -4.608441921924E-03 | -2.303151009127E-02 | 1.796333330666E-02 | -7.370211385986E-03 | 1.946835928239E-03 | -3.496498717655E-04 | 4.320518602535E-05 | -3.621302768046E-06 | 1.969012035575E-07 | -6.272085902805E-09 | 8.892616867E-11 |
| 8 | 0 | 2.503534714625E-03 | -9.510200062905E-03 | 1.896342763409E-02 | -1.768942983251E-02 | 1.356831602109E-02 | -8.092617923385E-03 | 3.45025888689E-03 | -1.032743948198E-03 | 2.1673599593E-04 | -3.159806862857E-05 | 3.120574457347E-06 | -1.983514778126E-07 | 7.300167271708E-09 | -1.179645720541E-10 |
| 9 | 0 | 4.956524944838E-02 | -7.079054940258E-03 | 1.718716430291E-02 | -2.740517229015E-02 | 2.728837252265E-02 | -1.867415813024E-02 | 8.893965020629E-03 | -2.967302883408E-03 | 6.940000959524E-04 | -1.127332239176E-04 | 1.241197964795E-05 | -8.809162840561E-07 | 3.628118971757E-08 | -6.5770026675E-10 |
| 10 | 0 | 3.446966216305E-02 | -4.577748485544E-03 | 8.750134341047E-03 | -4.441139117117E-03 | -1.08268307994E-03 | 2.180641637638E-03 | -1.22339335809E-03 | 4.104252852915E-04 | -9.258088391811E-05 | 1.43936922009E-05 | -1.517401346106E-06 | 1.030224397869E-07 | -4.039441579225E-09 | 6.910108795009E-11 |
| 11 | 0 | -6.499618073812E-03 | -1.216093178699E-02 | 1.390538135131E-02 | -9.455960787704E-03 | 3.758925079394E-03 | -3.580755321299E-04 | -5.740175048912E-04 | 3.945991180481E-04 | -1.343585925512E-04 | 2.809247883746E-05 | -3.731889461018E-06 | 3.068257948035E-07 | -1.423326339714E-08 | 2.847526036539E-10 |
| 12 | 0 | -4.283764140666E-02 | 3.751023913138E-02 | -2.96360880257E-02 | 1.816802274713E-02 | -8.239360761948E-03 | 2.746591232226E-03 | -7.12291155005E-04 | 1.532400053172E-04 | -2.740732009507E-05 | 3.813029200985E-06 | -3.788888248895E-07 | 2.467631480795E-08 | -9.341939572242E-10 | 1.552442382274E-11 |
| 13 | 0 | -1.513935273631E-01 | 9.867697902481E-02 | -5.70375542368E-02 | 2.745678277233E-02 | -1.015088545971E-02 | 2.658019999861E-03 | -4.675679574092E-04 | 5.332143637689E-05 | -3.873620939648E-06 | 2.026917337118E-07 | -1.285654952674E-08 | 9.917598305575E-10 | -4.765797600327E-11 | 9.176706269935E-13 |
| 14 | 0 | -1.167994688793E-01 | 6.228858388178E-02 | -3.090995680583E-02 | 1.273078411293E-02 | -4.27338103825E-03 | 1.141351272318E-03 | -2.365038658422E-04 | 3.712330533771E-05 | -4.311869182426E-06 | 3.603797009883E-07 | -2.082030969284E-08 | 7.78380337634E-10 | -1.662550088147E-11 | 1.493233650735E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.18 | printed | lens table of Example 900 in text.md |
| f_e1 | focal length of element 1 |  | 1356.725 | mm | 2300.878 | printed | lens table of Example 900 in text.md |
| f_e2 | focal length of element 2 |  | 12.289 | mm | 0.614 | printed | lens table of Example 900 in text.md |
| f_e3 | focal length of element 3 |  | -42.268 | mm | 2.233 | printed | lens table of Example 900 in text.md |
| f_e4 | focal length of element 4 |  | 16.257 | mm | 0.813 | printed | lens table of Example 900 in text.md |
| f_e5 | focal length of element 5 |  | -24.044 | mm | 1.202 | printed | lens table of Example 900 in text.md |
| f_e6 | focal length of element 6 |  | 9.67 | mm | 0.484 | printed | lens table of Example 900 in text.md |
| f_e7 | focal length of element 7 |  | -8.445 | mm | 0.422 | printed | lens table of Example 900 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
